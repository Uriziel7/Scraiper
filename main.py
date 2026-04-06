from fetcher import fetch_markdown
from ai_parser import extract_data, ai_model_name
from models import JobOffer

def main():
    url = "https://justjoin.it/job-offer/netguru-junior-mid-python-developer---freelance-warszawa-python"
    selected_pydantic_schema_model = JobOffer

    print(f"Sending url: {url}\nto the JinaAI API for Markdown conversion...")
    try:
        markdown_text = fetch_markdown(url)
    except Exception as e:
        print(f"\nAn error occured while downloading data from JinaAI API: {e}")
        return

    print(f"\nMarkdown analysis by {ai_model_name}")
    try:
        result_srt = (extract_data(markdown_text, selected_pydantic_schema_model)
                      .model_dump_json(indent=2))


        print(f"Final JSON:")
        print(result_srt)
        filename = "results.txt"
        print(f"\nScraping finished, saving results to {filename} file...")
        with open(filename, "w") as file:
            file.write(result_srt)


    except Exception as e:
        print(f"AI analysis failed: {e}")

if __name__ == "__main__":
    main()