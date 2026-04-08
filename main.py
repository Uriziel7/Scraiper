import argparse
import inspect
import os
import asyncio
import sys
import models
import helpers
from pydantic import BaseModel
from fetcher import fetch_markdown
from ai_parser import extract_data, ai_model_name


def get_available_models() -> dict[str, type[BaseModel]]:
    return {
        name: obj
        for name, obj in inspect.getmembers(models, inspect.isclass)
        if issubclass(obj, BaseModel) and obj is not BaseModel
    }


def print_available_models(available_models: dict[str, type[BaseModel]]) -> None:
    print("Available Schema models:")
    for name, model in available_models.items():
        print(f"\nModel: {name}")
        for field_name, field_info in model.model_fields.items():
            print(f"  - {field_name}: {field_info.annotation}")


def read_urls_from_file(file_path: str) -> list[str]:
    with open(file_path, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    if not urls:
        helpers.exit_program(f"Error: No URLs found in '{file_path}'.", 1)

    return urls


def save_to_file(filename: str, mode: str, scraping_results: list[tuple[str, str]]) -> None:
    with open(filename, mode, encoding="utf-8") as file:
        for url, scraped_json in scraping_results:
            file.write(f"URL: {url}\n")
            file.write(f"RESULT:\n{scraped_json}\n")
            file.write("=" * 60 + "\n\n")


async def scrape_markdown_data(urls: list[str], model_class: type[BaseModel]) -> list[tuple[str, str]]:
    try:
        fetched_markdowns = await fetch_markdown(urls)
        markdown_data_list = list(zip(urls, fetched_markdowns))
    except Exception as e:
        helpers.exit_program(f"Error occurred while downloading data from JinaAI API: {e}", 1)

    print(f"Markdown analysis by {ai_model_name}...")
    scraping_results = []
    
    for url, markdown_data in markdown_data_list:
        if not markdown_data:
            print(f"Skipping {url} due to missing markdown data.", file=sys.stderr)
            continue
            
        try:
            scraped_json = extract_data(markdown_data, model_class).model_dump_json(indent=4)
            scraping_results.append((url, scraped_json))
        except Exception as e:
            print(f"Skipping {url} due to AI analysis error: {e}", file=sys.stderr)
            
    return scraping_results


def process_urls(model_name: str, available_models: dict[str, type[BaseModel]], urls: list[str]) -> None:
    scrape_model_schema = available_models[model_name]
    final_results = asyncio.run(scrape_markdown_data(urls, scrape_model_schema))
    save_filename = "scrape_results.txt"
    
    if final_results:
        save_to_file(save_filename, "a", final_results)
        print(f"\nProcessed {len(final_results)} out of {len(urls)} URLs. Results saved to '{save_filename}'.")
    else:
        print("\nNo data was successfully scraped and parsed.", file=sys.stderr)


def main() -> None:
    parser = argparse.ArgumentParser(description="ScrAIper - AI-driven web scraping tool")
    parser.add_argument("url", nargs="?", help="URL to scrap")
    parser.add_argument("-f", "--file", help="Path to the file containing URLs for Batch Processing")
    parser.add_argument("-b", "--batch", help="Legacy flag for batch processing", action="store_true")
    parser.add_argument("-m", "--model", help="Name of the Pydantic Schema model to use")
    parser.add_argument("-l", "--list", action="store_true", help="List all available Pydantic Schema models and their fields")

    args = parser.parse_args()

    available_models = get_available_models()
    if not available_models:
        helpers.exit_program("No Pydantic models found in models.py.", 1)

    if args.list:
        print_available_models(available_models)
        return

    if not args.model:
        parser.error("Schema Model (-m) is required for scraping.")

    if args.model not in available_models:
        helpers.exit_program(
            f"Error: Model '{args.model}' not found.\n"
            f"Use the -l or --list flag to view all available models.", 1
        )

    if args.file:
        if args.url:
            parser.error("Cannot specify both a single URL and a file (-f) at the same time.")
            
        if not os.path.exists(args.file):
            helpers.exit_program(f"Error: File '{args.file}' not found.", 1)
            
        urls = read_urls_from_file(args.file)
        print("--- Batch Processing Mode ---")
        print(f"Found {len(urls)} URLs in '{args.file}'. Using Schema model: '{args.model}'.")
        process_urls(args.model, available_models, urls)
    elif args.url:
        urls = [args.url]
        process_urls(args.model, available_models, urls)


if __name__ == "__main__":
    main()
