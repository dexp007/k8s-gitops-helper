import os
import tempfile
import pytest
import yaml

from k8s_gitops_helper.generator import load_config, render_manifests, REQUIRED_FIELDS


@pytest.fixture
def sample_config():
    return {
        "name": "test-app",
        "image": "nginx:1.25",
        "port": 8080,
        "domain": "test.example.com",
        "replicas": 3,
    }


@pytest.fixture
def config_file(sample_config, tmp_path):
    config_path = tmp_path / "app-config.yaml"
    with open(config_path, "w") as f:
        yaml.dump(sample_config, f)
    return str(config_path)


def test_load_config_valid(config_file, sample_config):
    config = load_config(config_file)
    assert config == sample_config


def test_load_config_missing_fields(tmp_path):
    config_path = tmp_path / "incomplete.yaml"
    with open(config_path, "w") as f:
        yaml.dump({"name": "test"}, f)

    with pytest.raises(ValueError, match="Missing required fields"):
        load_config(str(config_path))


def test_load_config_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_config("/nonexistent/path/config.yaml")


def test_render_manifests_creates_files(sample_config, tmp_path):
    output_dir = str(tmp_path / "output")
    generated = render_manifests(sample_config, output_dir)

    assert len(generated) == 3
    assert os.path.exists(os.path.join(output_dir, "deployment.yaml"))
    assert os.path.exists(os.path.join(output_dir, "service.yaml"))
    assert os.path.exists(os.path.join(output_dir, "traefik-ingress.yaml"))


def test_render_manifests_deployment_content(sample_config, tmp_path):
    output_dir = str(tmp_path / "output")
    render_manifests(sample_config, output_dir)

    with open(os.path.join(output_dir, "deployment.yaml")) as f:
        content = f.read()

    assert "name: test-app" in content
    assert "image: nginx:1.25" in content
    assert "containerPort: 8080" in content
    assert "replicas: 3" in content


def test_render_manifests_service_content(sample_config, tmp_path):
    output_dir = str(tmp_path / "output")
    render_manifests(sample_config, output_dir)

    with open(os.path.join(output_dir, "service.yaml")) as f:
        content = f.read()

    assert "name: test-app" in content
    assert "type: ClusterIP" in content
    assert "targetPort: 8080" in content


def test_render_manifests_ingress_content(sample_config, tmp_path):
    output_dir = str(tmp_path / "output")
    render_manifests(sample_config, output_dir)

    with open(os.path.join(output_dir, "traefik-ingress.yaml")) as f:
        content = f.read()

    assert "name: test-app" in content
    assert "Host(`test.example.com`)" in content
    assert "kind: IngressRoute" in content
