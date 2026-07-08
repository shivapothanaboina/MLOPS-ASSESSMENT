import argparse
import json
import logging
import os
import sys
import time

import numpy as np
import pandas as pd
import yaml


def load_config(config_path):
    """Load and validate the YAML configuration file"""
    try:
        with open(config_path, "r") as file:
            config = yaml.safe_load(file)
        required_keys = ["seed", "window", "version"]
        for k in required_keys:
            if k not in config:
                raise ValueError(f"Missing requred configuaration key: {k}")
        return config
    except Exception as e:
        print(f"Error loading configuration: {e}")
        sys.exit(1)


def load_data(input_path):
    """Load and validate the csv dataset."""
    try:
        data = pd.read_csv(input_path)
        if data.empty:
            raise ValueError("Dataset is empty")
        if "close" not in data.columns:
            raise ValueError("Missing required column: close")
        return data
    except Exception as e:
        print(f"Error loading dataset:{e}")
        sys.exit(1)


def setup_logging(log_file):
    """configure logging for the application."""
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def main():
    start_time = time.time()

    parser = argparse.ArgumentParser(
        description="ML Assignment"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to input csv file"
    )
    parser.add_argument(
        "--config",
        required=True,
        help="Path to configure yaml file"
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to output metrics json file"
    )
    parser.add_argument(
        "--log-file",
        required=True,
        help="Path to log file"
    )

    args = parser.parse_args()

    setup_logging(args.log_file)
    logging.info("Application started")

    config = load_config(args.config)
    logging.info("configuration loaded successfully")

    data = load_data(args.input)
    logging.info(f"Dataset loaded successfully with {len(data)} rows")

    window = config["window"]
    data["rolling_mean"] = data["close"].rolling(window=window).mean()
    logging.info("Rolling mean calculated successfully")

    data["signal"] = (data["close"] > data["rolling_mean"]).astype(int)
    logging.info("signal generation completed")

    metrics = {
        "rows_processed": len(data),
        "signal_rate": float(data["signal"].mean()),
        "latency_ms": round((time.time() - start_time) * 1000, 2)
    }

    with open(args.output, "w") as file:
        json.dump(metrics, file, indent=4)

    logging.info("Metrics saved successfully")
    logging.info("Application finished successfully")


if __name__ == "__main__":
    main()