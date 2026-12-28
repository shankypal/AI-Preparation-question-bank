import os
from datasets import Dataset
from trl import SFTConfig, SFTTrainer

ds = Dataset.from_dict({"text":["Order A is ready.", "Order B is pending."]})
args = SFTConfig(output_dir="demo-sft", per_device_train_batch_size=1,
                 max_steps=1, report_to="none", bf16=False, fp16=False,
                 save_strategy="no")
trainer = SFTTrainer(model=os.environ["MODEL"], args=args, train_dataset=ds)
print(trainer.train().training_loss)
