from pathlib import Path


def write_snapshots(
    event_id: str,
    context_id: str,
    aligned: dict,
    out_dir: str = "data/snapshots",
):
    """
    Write PRE / EVENT / POST context snapshots to disk.
    """

    base_path = Path(out_dir) / event_id
    base_path.mkdir(parents=True, exist_ok=True)

    for window, df in aligned.items():
        file_path = base_path / f"{context_id}_{window}.csv"
        df.to_csv(file_path, index=False)
