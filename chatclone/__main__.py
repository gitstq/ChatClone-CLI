"""
ChatClone-CLI - Lightweight AI Chat Style Cloning & Analysis Engine
轻量级AI聊天风格克隆与分析引擎

Usage:
    chatclone analyze <input_file> [--format FORMAT] [--output OUTPUT]
    chatclone clone <input_file> [--prompt PROMPT] [--count N] [--output OUTPUT]
    chatclone compare <file_a> <file_b>
    chatclone import <source> [--input INPUT] [--output OUTPUT]
    chatclone report <input_file> [--output OUTPUT]
    chatclone demo

Options:
    -h, --help      Show this help message
    -v, --version   Show version
"""

import sys
import argparse
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    """Build the main argument parser."""
    parser = argparse.ArgumentParser(
        prog="chatclone",
        description="🎭 ChatClone-CLI - Lightweight AI Chat Style Cloning & Analysis Engine",
        epilog="轻量级AI聊天风格克隆与分析引擎 - Zero Dependencies, Pure Python",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-v", "--version", action="version", version="%(prog)s 1.0.0")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # analyze command
    analyze_parser = subparsers.add_parser(
        "analyze", help="🔍 Analyze chat style from message history"
    )
    analyze_parser.add_argument("input_file", help="Path to chat history file (JSON/TXT/CSV)")
    analyze_parser.add_argument("--format", choices=["json", "txt", "csv"], default="json",
                                help="Output format (default: json)")
    analyze_parser.add_argument("--output", "-o", help="Output file path")

    # clone command
    clone_parser = subparsers.add_parser(
        "clone", help="🎭 Generate text in a cloned writing style"
    )
    clone_parser.add_argument("input_file", help="Path to chat history file")
    clone_parser.add_argument("--prompt", "-p", default="", help="Topic or prompt for generation")
    clone_parser.add_argument("--count", "-n", type=int, default=5, help="Number of messages to generate (default: 5)")
    clone_parser.add_argument("--output", "-o", help="Output file path")

    # compare command
    compare_parser = subparsers.add_parser(
        "compare", help="📊 Compare writing styles between two chat histories"
    )
    compare_parser.add_argument("file_a", help="First chat history file")
    compare_parser.add_argument("file_b", help="Second chat history file")

    # import command
    import_parser = subparsers.add_parser(
        "import", help="📥 Import chat history from various platforms"
    )
    import_parser.add_argument("source", choices=["wechat", "telegram", "qq", "whatsapp", "generic"],
                               help="Source platform")
    import_parser.add_argument("--input", "-i", help="Input file path from platform export")
    import_parser.add_argument("--output", "-o", help="Output JSON file path")

    # report command
    report_parser = subparsers.add_parser(
        "report", help="📋 Generate a comprehensive style analysis report"
    )
    report_parser.add_argument("input_file", help="Path to chat history file")
    report_parser.add_argument("--output", "-o", help="Output report file path")

    # demo command
    subparsers.add_parser("demo", help="🎮 Run interactive demo with sample data")

    return parser


def main():
    """Main entry point."""
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    from chatclone.core.engine import ChatCloneEngine

    engine = ChatCloneEngine()

    try:
        if args.command == "analyze":
            engine.analyze(args.input_file, output_format=args.format, output_path=args.output)
        elif args.command == "clone":
            engine.clone(args.input_file, prompt=args.prompt, count=args.count, output_path=args.output)
        elif args.command == "compare":
            engine.compare(args.file_a, args.file_b)
        elif args.command == "import":
            engine.import_chat(args.source, input_path=args.input, output_path=args.output)
        elif args.command == "report":
            engine.report(args.input_file, output_path=args.output)
        elif args.command == "demo":
            engine.demo()
    except FileNotFoundError as e:
        print(f"\n❌ Error: File not found - {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⏹  Operation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
