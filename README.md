This project automates the process of collecting top news headlines from a public news website by using **Python**, **requests**, and **BeautifulSoup**.  
The scraped headlines are saved into a `.txt` file as required.

---

##  Objective
Build a Python script that:
1. Sends an HTTP GET request to a news website  
2. Parses the HTML content  
3. Extracts all `<h2>` headline tags  
4. Saves the headlines into `headlines.txt`

This demonstrates core skills in **web scraping, HTTP requests, HTML parsing, and automation**.

---

## 🛠Technologies Used
- **Python 3**
- **requests** (fetch webpage data)
- **BeautifulSoup (bs4)** (parse HTML)
- **File handling** (write to .txt)

---

##  Project Files
| File | Description |
|------|-------------|
| `task3_news_scraper.py` | Main scraping script |
| `headlines.txt` | Output file containing scraped headlines |
| `README.md` | Documentation of the project |

---

##  How to Run the Script

### **1. Install dependencies**
```bash
pip install requests beautifulsoup4
