import os
from io import BytesIO

from markitdown import MarkItDown, StreamInfo
from pydantic import Field


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: str = Field(
        description="Absolute or relative path to the document file to convert (e.g. /docs/report.pdf)"
    ),
) -> str:
    """Convert a document file on disk to markdown-formatted text.

    Reads the file at the given path, detects its format from the file
    extension, and returns the full document content as a markdown string.
    Supports any format that markitdown handles, including PDF (.pdf) and
    Word documents (.docx).

    When to use:
    - When the user provides a file path and wants its content extracted as markdown
    - When you need to read a local document to answer questions about its content
    - As a preprocessing step before summarising, quoting, or analysing a document

    When NOT to use:
    - When you already have binary content in memory — use binary_document_to_markdown instead
    - When the source is a URL — use a URL-based conversion tool instead
    - When the file has no extension or an unrecognised extension

    Examples:
    >>> document_path_to_markdown("/home/user/report.pdf")
    '# Report Title\\n\\nSection 1 ...'
    >>> document_path_to_markdown("notes.docx")
    '# Meeting Notes\\n\\n- Item one ...'
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"No file found at path: {file_path!r}")

    _, ext = os.path.splitext(file_path)
    file_type = ext.lstrip(".").lower()

    if not file_type:
        raise ValueError(
            f"Cannot determine file type: {file_path!r} has no extension."
        )

    with open(file_path, "rb") as f:
        binary_data = f.read()

    return binary_document_to_markdown(binary_data, file_type)
