from pathlib import Path
import numpy as np
from PIL import Image
import torch
from torchvision.models import mobilenet_v3_small, MobileNet_V3_Small_Weights
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

SUPPORTED = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

def run_pipeline(image_dir: Path, n_clusters: int = 5):
    paths = sorted(p for p in image_dir.rglob("*") if p.is_file() and p.suffix.lower() in SUPPORTED)
    if len(paths) < 2:
        raise ValueError(f"Add at least 2 images to {image_dir.resolve()} and try again.")
    if n_clusters < 2 or n_clusters > len(paths):
        raise ValueError(f"Clusters must be between 2 and {len(paths)}.")

    weights = MobileNet_V3_Small_Weights.DEFAULT
    preprocess = weights.transforms()
    model = mobilenet_v3_small(weights=weights)
    model.classifier = torch.nn.Identity()
    model.eval()

    vectors = []
    with torch.inference_mode():
        for path in paths:
            try:
                image = Image.open(path).convert("RGB")
                tensor = preprocess(image).unsqueeze(0)
                vectors.append(model(tensor).squeeze(0).cpu().numpy())
            except Exception as exc:
                raise ValueError(f"Could not process {path.name}: {exc}") from exc

    features = np.asarray(vectors, dtype=np.float32)
    labels = KMeans(n_clusters=n_clusters, random_state=42, n_init=10).fit_predict(features)
    coords = PCA(n_components=2, random_state=42).fit_transform(features)

    rows = []
    for path, label, xy in zip(paths, labels, coords):
        rows.append({
            "name": path.name,
            "relative_path": path.relative_to(image_dir).as_posix(),
            "cluster": f"UNKNOWN-CANDIDATE-{int(label)+1:03d}",
            "x": float(xy[0]),
            "y": float(xy[1]),
        })
    counts = {f"UNKNOWN-CANDIDATE-{i+1:03d}": int((labels == i).sum()) for i in range(n_clusters)}
    return {"images": rows, "counts": counts, "total": len(rows), "clusters": n_clusters}
