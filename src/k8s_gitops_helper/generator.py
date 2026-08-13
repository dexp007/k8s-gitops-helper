import os
from pathlib import Path
import yaml
from jinja2 import Environment, FileSystemLoader


REQUIRED_FIELDS = ("name", "image", "port", "domain", "replicas")

TEMPLATES = (
    "deployment.yaml.j2",
    "service.yaml.j2",
    "traefik-ingress.yaml.j2",
)


def load_config(config_path):
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    missing = [field for field in REQUIRED_FIELDS if field not in config]
    if missing:
        raise ValueError(f"Missing required fields in config: {', '.join(missing)}")

    return config


def get_template_dir():
    return os.path.join(os.path.dirname(__file__), "templates")


def render_manifests(config, output_dir):
    template_dir = get_template_dir()
    env = Environment(
        loader=FileSystemLoader(template_dir),
        keep_trailing_newline=True,
    )

    os.makedirs(output_dir, exist_ok=True)
    generated = []

    for template_name in TEMPLATES:
        template = env.get_template(template_name)
        rendered = template.render(**config)

        output_filename = template_name.replace(".j2", "")
        output_path = os.path.join(output_dir, output_filename)

        with open(output_path, "w") as f:
            f.write(rendered)

        generated.append(output_path)

    return generated
