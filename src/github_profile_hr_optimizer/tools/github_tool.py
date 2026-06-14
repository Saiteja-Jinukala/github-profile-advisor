import os
import requests
from typing import Type
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

class GithubProfileAnalyzerInput(BaseModel):
    """Input schema for GithubProfileAnalyzerTool."""
    username: str = Field(..., description="The GitHub username to fetch profile details for.")

class GithubProfileAnalyzerTool(BaseTool):
    name: str = "GithubProfileAnalyzerTool"
    description: str = (
        "Fetches profile information, pinned/public repositories, and statistics for a given GitHub username. "
        "Returns profile bio, location, company, followers, public repo count, and a structured list of repositories with descriptions and languages."
    )
    args_schema: Type[BaseModel] = GithubProfileAnalyzerInput

    def _run(self, username: str) -> str:
        headers = {
            "Accept": "application/vnd.github.v3+json"
        }
        # Support GITHUB_TOKEN for higher rate limits
        token = os.getenv("GITHUB_TOKEN")
        if token:
            headers["Authorization"] = f"token {token}"
            
        # 1. Fetch Profile Info
        profile_url = f"https://api.github.com/users/{username}"
        try:
            profile_response = requests.get(profile_url, headers=headers, timeout=10)
            if profile_response.status_code == 404:
                return f"Error: GitHub user '{username}' was not found. Please verify the username."
            elif profile_response.status_code == 403:
                return (
                    f"Error: Access forbidden (rate limit exceeded). "
                    f"If you are running unauthenticated, please set a GITHUB_TOKEN environment variable."
                )
            elif profile_response.status_code != 200:
                return f"Error: Received status code {profile_response.status_code} from GitHub API: {profile_response.text}"
            
            profile_data = profile_response.json()
        except Exception as e:
            return f"Error: Failed to connect to GitHub API: {str(e)}"

        # 2. Fetch Repositories
        repos_url = f"https://api.github.com/users/{username}/repos?sort=updated&per_page=30"
        try:
            repos_response = requests.get(repos_url, headers=headers, timeout=10)
            repos_data = repos_response.json() if repos_response.status_code == 200 else []
        except Exception:
            repos_data = []

        # 3. Format Response
        output = []
        output.append(f"=== GITHUB PROFILE ANALYSIS FOR '{username}' ===")
        output.append(f"Name: {profile_data.get('name', 'Not Specified')}")
        output.append(f"Bio: {profile_data.get('bio', 'No bio provided')}")
        output.append(f"Location: {profile_data.get('location', 'Not Specified')}")
        output.append(f"Company: {profile_data.get('company', 'Not Specified')}")
        output.append(f"Blog/Website: {profile_data.get('blog', 'None')}")
        output.append(f"Hireable Status: {profile_data.get('hireable', 'Not Specified')}")
        output.append(f"Public Repositories Count: {profile_data.get('public_repos', 0)}")
        output.append(f"Followers: {profile_data.get('followers', 0)}")
        output.append(f"Following: {profile_data.get('following', 0)}")
        output.append(f"Account Created At: {profile_data.get('created_at', 'N/A')}")
        
        output.append("\n=== PUBLIC REPOSITORIES (Top 30 sorted by recent activity) ===")
        if not repos_data or not isinstance(repos_data, list):
            output.append("No repositories found or could not fetch repository list.")
        else:
            for i, repo in enumerate(repos_data, 1):
                name = repo.get("name", "N/A")
                description = repo.get("description") or "No description provided."
                language = repo.get("language", "Not Specified")
                stars = repo.get("stargazers_count", 0)
                forks = repo.get("forks_count", 0)
                url = repo.get("html_url", "")
                created = repo.get("created_at", "N/A")
                updated = repo.get("updated_at", "N/A")
                license_info = repo.get("license")
                license_name = license_info.get("name") if license_info else "No license"
                
                output.append(f"{i}. Repo Name: {name}")
                output.append(f"   URL: {url}")
                output.append(f"   Primary Language: {language}")
                output.append(f"   Stars: {stars} | Forks: {forks}")
                output.append(f"   License: {license_name}")
                output.append(f"   Created: {created} | Last Active: {updated}")
                output.append(f"   Description: {description}")
                output.append("")

        return "\n".join(output)
