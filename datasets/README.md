# datasets/

Small **sample** datasets and pointers only. Do **not** commit large data to Git.

- Keep only tiny samples here (a few images, a short ROS bag) for quick testing.
- Store full datasets externally (object storage, Git LFS) and reference them.
- See [../DATASETS.md](../DATASETS.md) for the full catalog and download sources.

```
datasets/
├── samples/     # tiny examples safe to commit
└── .gitignore   # ignore large/raw data
```
