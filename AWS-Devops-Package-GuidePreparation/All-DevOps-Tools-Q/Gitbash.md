GitBash546:
1.
Difference between `git fork` and `git clone` for an interview:
### `git clone` 
*   **What it is:** `git clone` creates a local copy of a remote repository on our computer.
*   **Connection:** The clone is directly connected to the original repository. You can pull updates from it and (if you have permission) push changes directly to it.
*   **When to use it:** Use `clone` when we are a direct contributor to a project and have write access, or if you just want a local copy to look at without making changes.

### `git fork`
*   **What it is:** A `fork` is a personal, create a  copy of someone else's repository. It setup entire repo  in our own GitHub/GitLab account. 
When you fork a repository on GitHub, you're telling the platform:
"I want a separate version of this repository in my own GitHub account."

*   **When to use it:** Use `fork` when you want to contribute to a project you don't have write access to, which is the standard for open-source contributions.
=========================================================================================================
2.
Explain a scenario where you used git fork instead of git clone. Why was forking necessary?

I used git fork when  when i am doing internship in my clg on GitHub. Since I didn’t have write access to the original repository, I forked it into my GitHub account, made changes, and then created a pull request from my fork to the upstream repo.

Using git clone directly on the upstream repo wouldn't have helped because I couldn’t push changes or open a PR without a fork. So, forking gave me independence and write access on my own terms, while still contributing back to the main project.

=========================================================================================================
3.
What is the difference between git fetch and git pull, and when would you use each?

git fetch retrieves the latest changes from the remote repository without merging them into your current branch.

git pull does the same as fetch but also automatically merges the changes into your current branch.

=========================================================================================================

4.
Which command do you use more often — git fetch or git pull, and why?

git pull is essentially a shortcut that performs both a git fetch and a git merge. Instead of running two separate commands, I prefer to use. If there are more changes and If i look any suspicious , , I’ll temporarily switch to git fetch.

=========================================================================================================
What is the difference between git rebase and git merge? When would you use each?

GitMerge:
integrates changes by creating a new merge commit, preserving the history of both branches. Which means 
Combining changes from two branches and creating new merge commit 

GitRebase:
It will Reapplies the our commits on top of the updated base branch (Here we can say main )- Which also keeps start to latest point  

InShort:
git merge integrates changes by creating a new merge commit, preserving the history of both branches.
git rebase moves your branch on top of another, rewriting commit history to create a linear sequence.
=========================================================================================================
6.

Explain the Git branching strategy you used in your company. Align it with the open-source branching strategy followed by Kubernetes.

In my company, we followed a well-structured Git branching model similar to the Kubernetes project's workflow. Our strategy centered around four key branches:
They have their own aspects 

main – the default and stable development branch
feature/* – for all new features and enhancements
release/* – for preparing and testing production releases
hotfix/* – for urgent bug fixes or patches to production
This helped us maintain stability while enabling parallel development and quick recovery from issues.

=========================================================================================================
Explain a recent challenge you faced with Git and how you addressed it.
There are few key challenges I've faced with Git and what I learned from them

Merge Conflicts During Pulls 

I used to depend heavily on git pull without checking what changes others had pushed. This led to merge conflicts, especially in fast-moving branches. Eventually, I switched to using git fetch followed by a manual merge or rebase, which gave me more control over how I integrated changes.

Confusion Between Fork and Clone in Open-Source Work
When I first started contributing to open-source, I cloned repositories directly and couldn’t push my changes. I realized I should’ve used git fork to create my own copy of the repo on GitHub. After forking, I was able to push changes to my own version and submit pull requests to the original repositor

=========================================================================================================
.
## Question  
How do you handle merge conflicts in Git? 
### 📝 Short Explanation  
Merge conflicts are a common part of collaborative Git workflows. 
## ✅ Answer  
When we  encounter a merge conflict, we pause to understand which files are affected, examine the conflicting changes, and manually resolve them using a visual diff tool or editor. Once resolved, I mark the conflicts as resolved, stage the changes, and complete the merge or rebase.

=========================================================================================================
9.
Have you ever used Git tags? If yes, why?

we  use Git tags to improve visibility, traceability, and control in software releases — they’re lightweight, powerful, and essential in production workflows.
Marking release points: Helps indicate stable or milestone commits
🔄 Rollback support: Easily check out a tag to return to a known good state
🧪 Versioned builds: Many CI systems trigger builds based on tags
🔖 Consistent releases: Tags act like bookmarks for deployments or patch notes

=========================================================================================================
10.

How do you combine multiple commits into a single commit in Git?

I use interactive rebase to squash multiple commits into a single, meaningful commit before pushing my changes. This helps in keeping the Git history clean and easy to read.

=========================================================================================================
Explain 10 Git commands that you use on a day-to-day basis. What are they used for?

## ✅ Answer  
Here are 10 Git commands I use regularly and what I use them for:

---
### 1. `git clone`
```bash
git clone https://github.com/org/repo.git
```
📦 Used to create a local copy of a remote repository when starting a new task or joining a project.


### 2. `git status`
```bash
git status
```
🧭 Shows the current state of the working directory — what’s staged, unstaged, and untracked.

---

### 3. `git add`
```bash
git add file.py
git add .
```
📝 Stages changes before committing. I use this before `git commit` to mark files I want to include.

---

### 4. `git commit`
```bash
git commit -m "Fix login bug"
```
💾 Saves a snapshot of the staged changes with a message describing the purpose.

---

### 5. `git push`
```bash
git push origin feature-branch
```
🚀 Uploads local commits to the remote repository, usually after a commit or merge.

---

### 6. `git pull`
```bash
git pull origin main
```
🔄 Fetches changes from the remote and merges them into the current branch — helps keep in sync with team updates.

---

### 7. `git fetch`
```bash
git fetch origin
```
📥 Downloads changes from the remote without merging — I use this when I want to review changes before integrating.

---

### 8. `git branch`
```bash
git branch
git branch feature/login
```
🌿 Lists all branches or creates a new one. Branching is the foundation of my feature workflows.

---

### 9. `git checkout`
```bash
git checkout main
git checkout -b hotfix/typo
```
🧳 Switches between branches or creates and switches in one go. I use this constantly during development.

---

### 10. `git rebase`
```bash
git rebase main
```
📚 Re-applies commits from one branch on top of another. Useful for maintaining a clean commit history before merging.

---

=========================================================================================================
I want to ignore pushing changes to a specific file in Git. How can I do it?

.gitignore lists file patterns Git should ignore so they aren't added to the repository (e.g., build artifacts, IDE settings, and secrets).  
When you run git add, Git skips matching files; files already tracked remain tracked until you remove them (git rm --cached) and commit.

=========================================================================================================
## Question  
What is the purpose of the `.git` folder in a Git repository?

## ✅ Answer  
The `.git` folder contains all the metadata, configuration, and object database Git needs to manage version control. It is what transforms an ordinary directory into a Git repository.

=========================================================================================================
Can you restore a deleted .git folder?

No, you cannot restore a deleted .git folder on your own unless you have:

A backup of the folder (manual or automated), or
A remote copy of the repository (e.g., on GitHub or GitLab)

The .git/ folder is the heart of the Git repo — it contains:

All your commits
Branch info
Tags
Staging data
Remote config
=========================================================================================================


=========================================================================================================


=========================================================================================================
