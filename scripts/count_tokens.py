import argparse
from typing import Dict, List, Any
from agent_c.agent_runtimes.runtimes import RuntimeFactory
from dotenv import load_dotenv


from agent_c.serializers import compare_token_counts_for_all_serializers, get_serializer_by_name

def count_tokens_in_file(file_name: str, runtime) -> None:
    print(f"\nFile: {file_name}")
    with open(file_name, 'r') as f:
        contents = f.read()

    tokens = runtime.count_tokens(contents)
    print(f"File Tokens: {tokens}")

def compare_file(file_name: str, runtime, save_serializations: bool = False) -> None:
    with open(file_name, 'r') as f:
        contents = f.read()

    file_ext = file_name.split('.')[-1].lower()
    if file_ext in ['json', 'jsonl']:
        serializer = 'json'
    elif file_ext in ['yaml', 'yml']:
        serializer = 'yaml'
    elif file_ext == 'toon':
        serializer = 'toon'
    elif file_ext == 'csv':
        serializer = 'csv'
    else:
        serializer = None

    if serializer is not None:
        data = get_serializer_by_name(serializer).deserialize(contents)
    else:
        data = contents

    print(f"\nFile: {file_name}")
    token_counts: Dict[str, Dict[str, Any]] = compare_token_counts_for_all_serializers(data, runtime)

    original_tokens = runtime.count_tokens(contents)
    print(f"Original File Tokens: {original_tokens}")

    for serializer_name, result in token_counts.items():
        print(f"{serializer_name} Tokens: {result['token_count']}")
        if save_serializations:
            with open(f"{file_name}.{serializer_name.lower()}", 'w') as out_f:
                out_f.write(result['serialized_str'])


def main(file_names: List[str], compare: bool,  vendor: str = "claude", save_serializations: bool = False) -> None:
    load_dotenv(".env", override=True)
    factory: RuntimeFactory = RuntimeFactory()
    runtime = factory.get_vendor_runtime_for_user(vendor=vendor)
    if compare:
        for file_name in file_names:
            compare_file(file_name, runtime, save_serializations)
        return

    for file_name in file_names:
        count_tokens_in_file(file_name, runtime)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Count tokens in files using Agent C runtime.", add_help=True)
    parser.add_argument("files", metavar="F", type=str, nargs="+", help="Files to process")
    parser.add_argument("--compare", action="store_true", help="Compare token counts across serializers")
    parser.add_argument("--save", action="store_true", help="Save serialized outputs when comparing")
    parser.add_argument("--vendor", type=str, default="claude", help="Vendor runtime to use (default: claude)")


    args = parser.parse_args()
    main(args.files, args.compare, args.vendor, args.save)