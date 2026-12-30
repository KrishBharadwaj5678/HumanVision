from rfdetr import RFDETRSmall
from config import DATASET_DIR, OUTPUT_DIR

model = RFDETRSmall()

model.train(
  dataset_dir=DATASET_DIR,
  epochs=100,
  batch_size=1,
  grad_accum_steps=4,
  lr=1e-4,
  output_dir=OUTPUT_DIR,
  early_stopping=True,
  num_workers=0
)

print("RF-DETR Training Complete!")