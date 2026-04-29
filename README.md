# AI/ML Systems Portfolio

A portfolio of applied AI and machine learning projects covering agentic systems, computer vision, generative modeling, diffusion models, and LLM fine-tuning. The repository is organized as a cleaned project collection with notebooks, Python scripts, experiment outputs, visualizations, and evaluation artifacts.

## Highlights

- Built Kafka-based agentic services for weather monitoring, delivery adjustment, and system monitoring workflows.
- Ran CIFAR-10 CNN experiments comparing depth, batch normalization, dropout, and activation functions.
- Developed an agentic CIFAR-10 classifier workflow with performance dashboards and prediction analysis.
- Trained and evaluated DCGAN models for CIFAR-10 image generation.
- Fine-tuned Qwen text-to-SQL models with QLoRA and compared baseline vs fine-tuned outputs.
- Built diffusion model experiments including one-step diffusion and DDPM ship image generation.

## Project Gallery

### DDPM Ship Generation

![DDPM ship samples](diffusion-models/ddpm-ship-generation/diffusion_outputs/ship_contact_sheet.png)

![DDPM training curve](diffusion-models/ddpm-ship-generation/diffusion_outputs/training_loss_curve.png)

### DCGAN on CIFAR-10

![DCGAN progression](dcgan-cifar10/progression.png)

![DCGAN generated samples](dcgan-cifar10/final_generated.png)

### CIFAR-10 Model Experiments

![CNN experiment comparison](cnn-cifar10-experiments/results/all_experiments_comparison.png)

![Agentic CIFAR-10 dashboard](agentic-cifar10-classifier/performance_dashboard.png)

## Repository Structure

```text
agentic-systems/              Kafka publish/subscribe agent workflows
cnn-cifar10-experiments/      CNN architecture experiments and result visualizations
agentic-cifar10-classifier/   Agentic image classification workflow and dashboards
dcgan-cifar10/                DCGAN training notebooks, generated samples, and slides
text-to-sql-qlora/            QLoRA fine-tuning notebooks and evaluation artifacts
diffusion-models/             One-step diffusion and DDPM image generation experiments
```

## Tech Stack

- Python
- Jupyter Notebook
- PyTorch
- TensorFlow / Keras
- Hugging Face Transformers
- QLoRA / PEFT
- Kafka
- Pandas / NumPy
- Matplotlib / Seaborn

## Included Artifacts

This repository keeps the files that are useful for portfolio review:

- Source notebooks and Python scripts
- Result images and experiment plots
- Small JSON/CSV/TXT evaluation outputs
- Presentation decks for selected generative AI work

Large generated assets are intentionally excluded:

- Datasets
- Virtual environments
- Model weights
- Training checkpoints
- Optimizer and scheduler states

## Featured Results

### Text-to-SQL QLoRA

For one QLoRA run, the fine-tuned model improved parse rate from `0.0` to `0.9` and keyword F1 from `0.019` to `0.729` on the saved evaluation sample.

For the 7B artifact run, the fine-tuned model improved exact match from `0.025` to `0.1` and parse rate from `0.4` to `0.975`.

### CIFAR-10 Experiments

The CIFAR-10 experiments compare model design choices across batch normalization, dropout, network depth, and activation functions. Results are stored under `cnn-cifar10-experiments/results`.

### Diffusion Models

The diffusion modules include one-step diffusion outputs and a DDPM ship generation experiment with training curves, sampling steps, EMA comparison, and generated image contact sheets.

## Notes

This is a portfolio-oriented repository. The notebooks can be used for review and reproduction, but some experiments may require downloading public datasets or configuring GPU-capable Python environments.
