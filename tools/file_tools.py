"""Text-file tools restricted to the project's workspace directory."""
from pathlib import Path, PureWindowsPath

WORKSPACE = Path(__file__).resolve().parent.parent / 'workspace'
MAX_FILE_BYTES = 1_000_000


def safe_path(filename: str) -> Path:
    windows_path = PureWindowsPath(filename)
    if (not filename.strip() or windows_path.drive or windows_path.root
            or ':' in filename or Path(filename).is_absolute()):
        raise ValueError('Use a relative filename inside workspace.')
    root = WORKSPACE.resolve()
    path = (root / filename).resolve()
    if path == root or not path.is_relative_to(root):
        raise ValueError('Access outside workspace denied')
    return path


def write_file(filename: str, content: str) -> str:
    """Create or update a UTF-8 text file inside workspace. Existing contents are replaced."""
    path = safe_path(filename)
    if len(content.encode('utf-8')) > MAX_FILE_BYTES:
        raise ValueError('File exceeds the 1 MB limit.')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')
    return f'File created or updated: {filename}'


def read_file(filename: str) -> str:
    """Read a UTF-8 text file inside workspace (up to 1 MB)."""
    path = safe_path(filename)
    if not path.is_file():
        raise FileNotFoundError(f'File not found: {filename}')
    if path.stat().st_size > MAX_FILE_BYTES:
        raise ValueError('File exceeds the 1 MB limit.')
    return path.read_text(encoding='utf-8')


def list_files() -> list[str]:
    """List workspace files in sorted order, excluding links outside workspace."""
    WORKSPACE.mkdir(parents=True, exist_ok=True)
    root = WORKSPACE.resolve()
    return sorted(p.relative_to(root).as_posix() for p in root.rglob('*')
                  if p.is_file() and p.resolve().is_relative_to(root))
