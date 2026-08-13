import argparse
import sys

from k8s_gitops_helper.generator import load_config, render_manifests


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Kubernetes GitOps Helper - Generate K8s manifests from YAML config",
    )
    parser.add_argument(
        "-c", "--config",
        required=True,
        help="Path to the input YAML config file (e.g., app-config.yaml)",
    )
    parser.add_argument(
        "-o", "--output",
        default="output",
        help="Output directory for generated manifests (default: output/)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    try:
        config = load_config(args.config)
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    generated = render_manifests(config, args.output)

    print(f"Generated {len(generated)} manifest(s) in '{args.output}/':")
    for path in generated:
        print(f"  - {path}")


if __name__ == "__main__":
    main()
