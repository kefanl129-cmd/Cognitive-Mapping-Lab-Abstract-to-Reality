#!/usr/bin/env python3

import os
import sys
import time

import rclpy
from rclpy.node import Node

from aimdk_msgs.srv import (
    SetMcPresetMotion, PlayAudioFile, SetMcInputSource, PlayTts,
)
from aimdk_msgs.msg import (
    McPresetMotion, McControlArea, RequestHeader, CommonState,
    McLocomotionVelocity, MessageHeader,
)


class Config:
    # 机器人本机上的音频路径
    AUDIO_PATH = "/agibot/data/var/interaction/tts_cache/normal/demo.wav"
    SONG_SECONDS = 200.0      # 仅用于预览提示
    START = 0.0               # 整体时间偏移
    AUDIO_PRIORITY = 6

    # 开场白（留空字符串则不说话）
    INTRO_TEXT = "大家好，我来跳一段舞"
    INTRO_DELAY = 3.0         # 说完后等几秒再开始舞蹈

    # (开始秒数, motion_id, area_id, 名称)
    # area: 1左手 2右手 3双手 11全身
    MOTIONS = [
        (0.0,  1002, 2,  "右手挥手"),
        (7.0,  1007, 3,  "双手比心"),
        (14.0, 3011, 11, "加油"),
        (21.0, 3007, 11, "动感光波"),
        (30.0, 1004, 2,  "右手飞吻"),
        (38.0, 3031, 11, "拜拜"),
    ]

    # (开始秒数, 持续秒数, 角速度 rad/s, 名称)；正数向左，负数向右
    # 角速度范围 0.1 ~ 1.0，先用小值
    ANGULAR = 0.3
    TURNS = [
        (21.0, 4.0,  ANGULAR, "动感光波-向左"),
        (25.0, 4.0, -ANGULAR, "动感光波-向右"),
        (30.0, 6.0, -ANGULAR, "飞吻-向右转"),
        (38.0, 6.0,  ANGULAR, "拜拜-向左转"),
    ]


def show_timeline(cfg):
    print("\n========== DANCE TIMELINE ==========")
    print(f"开场白: {cfg.INTRO_TEXT or '(无)'}")
    for start, motion, area, name in cfg.MOTIONS:
        print(f"{cfg.START + start:6.1f}s | {name:10s} | motion={motion} | area={area}")
    print("---------- TURNS ----------")
    for start, dur, w, name in cfg.TURNS:
        d = "左" if w > 0 else "右"
        print(f"{cfg.START + start:6.1f}s | {name:12s} | {dur:.1f}s | {w:+.2f} rad/s ({d})")
    last = max(cfg.START + s for s, *_ in cfg.MOTIONS)
    print(f"最后一个动作 {last:.1f}s，歌曲时长 {cfg.SONG_SECONDS:.0f}s")
    print("====================================\n")


class DanceNode(Node):
    def __init__(self):
        super().__init__("robot_dance_node")
        self.cfg = Config
        self.motion_client = self.create_client(
            SetMcPresetMotion, "/aimdk_5Fmsgs/srv/SetMcPresetMotion")
        self.audio_client = self.create_client(
            PlayAudioFile, "/aimdk_5Fmsgs/srv/PlayAudioFile")
        self.input_client = self.create_client(
            SetMcInputSource, "/aimdk_5Fmsgs/srv/SetMcInputSource")
        self.tts_client = self.create_client(
            PlayTts, "/aimdk_5Fmsgs/srv/PlayTts")
        self.vel_pub = self.create_publisher(
            McLocomotionVelocity, "/aima/mc/locomotion/velocity", 10)

        self.angular = 0.0
        self.t0 = None
        self.turn_timer = None
        self.wait_services()

    def wait_services(self):
        for client, name in ((self.motion_client, "动作"),
                             (self.audio_client, "音频"),
                             (self.input_client, "输入源"),
                             (self.tts_client, "语音")):
            while not client.wait_for_service(timeout_sec=2.0):
                self.get_logger().info(f"等待 {name} Service...")
        self.get_logger().info("所有 Service 已就绪")

    def call_service(self, client, request, timeout, retries=1):
        future = None
        for i in range(retries):
            future = client.call_async(request)
            rclpy.spin_until_future_complete(self, future, timeout_sec=timeout)
            if future.done():
                break
            self.get_logger().info(f"重试 [{i}]")
        if future is None or not future.done():
            self.get_logger().error("Service 请求超时")
            return None
        try:
            return future.result()
        except Exception as e:
            self.get_logger().error(f"Service 调用异常: {e}")
            return None

    # ---------- 语音 ----------
    def say(self, text):
        req = PlayTts.Request()
        req.tts_req.text = text
        req.tts_req.domain = "demo_client"
        req.tts_req.trace_id = "dance"
        req.tts_req.is_interrupted = True
        req.tts_req.priority_weight = 0
        req.tts_req.priority_level.value = 6
        req.header.header.stamp = self.get_clock().now().to_msg()
        resp = self.call_service(self.tts_client, req, 0.25, retries=8)
        ok = resp is not None and resp.tts_resp.is_success
        self.get_logger().info("语音已发送" if ok else "语音发送失败")
        return ok

    # ---------- 输入源（转向必须先注册） ----------
    def register_input_source(self):
        req = SetMcInputSource.Request()
        req.action.value = 1001
        req.input_source.name = "node"
        req.input_source.priority = 40
        req.input_source.timeout = 1000
        req.request.header.stamp = self.get_clock().now().to_msg()
        resp = self.call_service(self.input_client, req, 0.25, retries=8)
        if resp is None:
            return False
        self.get_logger().info(f"输入源注册: state={resp.response.state.value}")
        return True

    # ---------- 音频 ----------
    def play_audio(self):
        path = self.cfg.AUDIO_PATH
        req = PlayAudioFile.Request()
        req.file.pkg_name = "demo_client"
        req.file.file_name = os.path.basename(path)
        req.file.file_path = os.path.dirname(path) + "/"
        req.file.priority = self.cfg.AUDIO_PRIORITY
        req.file.priority_weight = 0
        req.request.header.stamp = self.get_clock().now().to_msg()
        resp = self.call_service(self.audio_client, req, 1.0, retries=5)
        if resp is None:
            return False
        ok = resp.reponse.status.value == 1
        self.get_logger().info("音乐播放请求已提交" if ok else "音乐播放失败")
        return ok

    # ---------- 预设动作 ----------
    def do_motion(self, motion_id, area_id):
        req = SetMcPresetMotion.Request()
        req.header = RequestHeader()
        req.motion = McPresetMotion()
        req.area = McControlArea()
        req.motion.value = motion_id
        req.area.value = area_id
        req.interrupt = False
        req.header.stamp = self.get_clock().now().to_msg()
        resp = self.call_service(self.motion_client, req, 0.25, retries=8)
        if resp is None:
            return False
        code = resp.response.header.code
        state = resp.response.state.value
        self.get_logger().info(f"Motion Response: code={code}, state={state}")
        return code == 0 or state == CommonState.RUNNING

    # ---------- 转向：50 Hz 定时器按时间表发角速度 ----------
    def current_angular(self):
        if self.t0 is None:
            return 0.0
        now = time.monotonic() - self.t0
        for start, dur, w, _ in self.cfg.TURNS:
            s = self.cfg.START + start
            if s <= now < s + dur:
                return w
        return 0.0

    def publish_velocity(self):
        w = self.current_angular()
        self.angular = w
        msg = McLocomotionVelocity()
        msg.header = MessageHeader()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.source = "node"
        msg.forward_velocity = 0.0
        msg.lateral_velocity = 0.0
        msg.angular_velocity = float(w)
        self.vel_pub.publish(msg)

    def stop_turning(self):
        """连发几次零速度，确保停稳。"""
        msg = McLocomotionVelocity()
        msg.header = MessageHeader()
        msg.source = "node"
        for _ in range(10):
            msg.header.stamp = self.get_clock().now().to_msg()
            self.vel_pub.publish(msg)
            time.sleep(0.02)

    # ---------- 调度 ----------
    def run_dance(self, use_music, use_turn, use_say):
        if use_turn and not self.register_input_source():
            self.get_logger().warn("输入源注册失败，本次不转向，仅执行动作")
            use_turn = False

        if use_say and self.cfg.INTRO_TEXT:
            self.say(self.cfg.INTRO_TEXT)
            time.sleep(self.cfg.INTRO_DELAY)

        if use_music and not self.play_audio():
            self.get_logger().warn("音乐启动失败，仅执行动作")

        self.t0 = time.monotonic()
        if use_turn:
            self.turn_timer = self.create_timer(0.02, self.publish_velocity)

        ends = [self.cfg.START + s for s, *_ in self.cfg.MOTIONS]
        if use_turn:
            ends += [self.cfg.START + s + d for s, d, *_ in self.cfg.TURNS]
        end_time = max(ends) + 1.0

        pending = list(self.cfg.MOTIONS)
        last_w = 0.0
        while rclpy.ok():
            now = time.monotonic() - self.t0
            if now > end_time:
                break

            while pending and now >= self.cfg.START + pending[0][0]:
                _, motion_id, area_id, name = pending.pop(0)
                self.get_logger().info(f"执行动作: {name}")
                if not self.do_motion(motion_id, area_id):
                    self.get_logger().error(f"动作执行失败: {name}")
                now = time.monotonic() - self.t0

            if use_turn and self.angular != last_w:
                self.get_logger().info(f"角速度 -> {self.angular:+.2f} rad/s")
                last_w = self.angular

            rclpy.spin_once(self, timeout_sec=0.02)

        if self.turn_timer is not None:
            self.turn_timer.cancel()
        self.angular = 0.0
        self.stop_turning()
        self.get_logger().info("舞蹈任务执行完成")


def main():
    rclpy.init()
    node = None
    try:
        show_timeline(Config)
        if "--dry-run" in sys.argv:
            return

        node = DanceNode()
        input("\n确认机器人稳定站立，周围 3 米内清空，急停可用。\n按 Enter 开始...")
        node.run_dance(
            use_music="--no-music" not in sys.argv,
            use_turn="--no-turn" not in sys.argv,
            use_say="--no-say" not in sys.argv,
        )
    except KeyboardInterrupt:
        print("\n收到中断信号")
    except Exception as e:
        print(f"\n程序异常: {e}")
    finally:
        if node is not None:
            try:
                node.stop_turning()
            except Exception:
                pass
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()