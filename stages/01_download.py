import os
import subprocess
import shutil

def download_data():
    repo_url = "https://github.com/IUPAC/Dissociation-Constants"
    download_dir = "download/repo"
    
    if os.path.exists(download_dir):
        shutil.rmtree(download_dir)
        
    print(f"Cloning {repo_url} to {download_dir}...")
    subprocess.run(["git", "clone", "--depth", "1", repo_url, download_dir], check=True)
    print("Download complete.")

if __name__ == "__main__":
    download_data()
