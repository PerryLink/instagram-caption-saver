"""测试发布准备相关项目文件。"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_github_test_workflow_exists():
    """测试 CI 工作流文件存在。"""
    assert (PROJECT_ROOT / ".github" / "workflows" / "test.yml").exists()


def test_github_publish_workflow_exists():
    """测试发布工作流文件存在。"""
    assert (PROJECT_ROOT / ".github" / "workflows" / "publish.yml").exists()


def test_license_file_exists():
    """测试 LICENSE 文件存在。"""
    assert (PROJECT_ROOT / "LICENSE").exists()


def test_changelog_file_exists():
    """测试 CHANGELOG 文件存在。"""
    assert (PROJECT_ROOT / "CHANGELOG.md").exists()


def test_pyproject_uses_spdx_license_string():
    """pyproject 应使用 SPDX license 字符串。"""
    content = (PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8")

    assert 'license = "MIT"' in content
