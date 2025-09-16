CREATE TABLE IF NOT EXISTS cameras (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT,
  location GEOGRAPHY(POINT, 4326),
  rtsp_url TEXT,
  intersection_id UUID,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS intersections (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT,
  created_at TIMESTAMP DEFAULT now()
);

-- lightweight detections table (for dev)
CREATE TABLE IF NOT EXISTS detections (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  camera_id TEXT,
  ts TIMESTAMP DEFAULT now(),
  track_id TEXT,
  class TEXT,
  bbox JSONB,
  confidence REAL
);