# The Uncharted Signal
**Dynamic Biodiversity Discovery & Adaptive Unknown Species Intelligence**  
Team NDSA

An exploratory, image-only prototype that extracts visual embeddings from wildlife images, groups similar observations, and presents clusters for human review. Clusters are not species labels and do not establish new-species discovery.

## Team
- Ajay A
- Mahadev S
- Neshika K
- Narmadha R

## Quick start (Windows PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
mkdir data\images
# Copy wildlife images into data\images (subfolders are supported)
python app.py
```
Open http://127.0.0.1:5000

The first run may download pretrained MobileNetV3-Small weights through Torchvision. Internet access is required for that download unless weights are already cached.

## What it does
1. Reads supported images from `data/images`.
2. Extracts MobileNetV3-Small image embeddings.
3. Reduces embeddings to two dimensions with PCA for visualisation.
4. Clusters embeddings with K-Means.
5. Displays image thumbnails, temporary cluster IDs, and cluster sizes for human review.

## Important limitations
- Image-only; no audio, metadata fusion, or incremental learning.
- K-Means groups are exploratory visual-similarity groups, not species identities.
- The app does not confirm unknown or new species.
- PCA plots and cluster assignments depend on the chosen sample and parameters.
- Do not treat cluster IDs or distances as calibrated confidence scores.

## Repository layout
```text
app.py
src/
  pipeline.py
  __init__.py
templates/
  index.html
data/
  images/          # add your own permitted images; not committed
docs/
  TEAM.md
  PROJECT_DOCUMENTATION.md
  DATA_PROVENANCE.md
  MODEL_CARD.md
results/
  README.md
```

## Data and licensing
Only add images you have permission to use. Keep source URLs, licences, observation IDs and attribution in a separate manifest. Do not upload restricted datasets or personal data.
