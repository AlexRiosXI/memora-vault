import argparse
from memora_vault.run import Run
from memora_vault.apis.aws import get_aws_credentials

from memora_vault.utils.logger import run_logger

def main():
    
    parser = argparse.ArgumentParser(prog="memora-vault", description="Herramienta CLI para backups de MySQL")
    subparsers = parser.add_subparsers(dest="command",required=True)

    run_parser = subparsers.add_parser("run", help="Ejecutar un work")
    run_parser.add_argument("file_name", type=str, help="Nombre del archivo de backup")

    args = parser.parse_args()

    if args.command == "run":
        run_logger.info("Running memora vault")
        run = Run(args.file_name)
        run.run_work()

if __name__ == "__main__":
    main()