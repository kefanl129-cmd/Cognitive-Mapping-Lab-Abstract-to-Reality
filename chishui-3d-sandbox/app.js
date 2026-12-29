function point(v) {
  return [Number(v[0]), Number(v[1])];
}

function drawMapPhase(p) {
  if (!mapReady) return;

  const redPath = p.red.map(point);
  const bluePath = p.blue.map(point);
  const cross = point(p.cross);
  const cam = point(p.cam);

  const valid = arr =>
    arr.every(v => Array.isArray(v)
      ? v.every(Number.isFinite)
      : Number.isFinite(v));

  if (!valid(redPath) || !valid(bluePath) || !valid(cross) || !valid(cam)) {
    setStatus("高德坐标无效，已保留本地沙盘", true);
    return;
  }

  if (mapOverlays.length) {
    map.remove(mapOverlays);
  }

  const red = new AMap.Polyline({
    path: redPath,
    strokeColor: "#ff5f55",
    strokeWeight: 7,
    strokeOpacity: 0.95,
    showDir: true
  });

  const blue = new AMap.Polyline({
    path: bluePath,
    strokeColor: "#5792c6",
    strokeWeight: 5,
    strokeOpacity: 0.8,
    strokeStyle: "dashed"
  });

  const marker = new AMap.Marker({
    position: cross,
    anchor: "bottom-center"
  });

  const halo = new AMap.Circle({
    center: cross,
    radius: 800,
    strokeColor: "#f2ca70",
    strokeWeight: 3,
    fillColor: "#f2ca70",
    fillOpacity: 0.12
  });

  mapOverlays = [red, blue, halo, marker];
  map.add(mapOverlays);
  map.setZoomAndCenter(9.8, cam, false, 700);
}
