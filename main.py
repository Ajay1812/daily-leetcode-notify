import requests
import subprocess
from utils.html2md import convert_html2_md, write_file

def fetch_daily_leetcode():
    # random question -> /random
    url = "https://leetcode-api-pied.vercel.app/daily"
    
    try:
        response = requests.get(url).json()
        print(response)
        question_id = response["question"]["questionFrontendId"]
        title = response["question"]["title"]
        title_slug = response["question"]["titleSlug"]
        link = f"https://leetcode.com/problems/{title_slug}"
        question_difficulty = response["question"]["difficulty"]
        content = response["question"]["content"]
        
        markdown_file = convert_html2_md(html_data = content)
        path = write_file(markdown=markdown_file, title_slug=title_slug)
        
        message = f"Problem #{question_id}: ({question_difficulty})\nLink:\n{link}\n\nSaved:\n{path}"
        subprocess.run(["notify-send", f"🧠 Daily Leetcode:\n {title} \n", message])
        subprocess.run(["xdg-open", str(path)])

    except Exception as e:
        return subprocess.run(['notify-send', '⚠️ LeetCode Error', str(e)])
    
if __name__ == "__main__":
    fetch_daily_leetcode()