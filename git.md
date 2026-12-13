# Git Notes

> Learning Git step by step. Concept → Command → Context → Example.

## Chapter 1 — Git Basics

### 1. Git Repository

Git Repository = 本地项目的版本管理系统。

```bash
git init
```

在当前目录初始化 Git Repository。

### 2. Three Areas

Git 有三个核心区域：

| Area | 我的理解 |
|---|---|
| Working Directory | 我实际写代码、修改文件的地方 |
| Staging Area | 我准备提交的内容 |
| Local Repository | 已经 commit 的版本历史 |

```text
Working Directory
       |
    git add
       ↓
  Staging Area
       |
   git commit
       ↓
Local Repository
```

## Chapter 2 — Status

### 1. git status

查看当前 Git 状态。

```bash
git status
```

可以看到：
- 当前 branch
- 哪些文件 modified
- 哪些文件 untracked
- 哪些文件 staged
- 是否有东西需要 commit

### 2. File States

| State | 含义 |
|---|---|
| Untracked | Git 还没有跟踪这个文件 |
| Modified | 文件修改了，但还没 stage |
| Staged | 已经放进 Staging Area |
| Committed | 已经保存到 Repository History |

## Chapter 3 — Add

### 1. git add

把当前文件的修改放进 Staging Area。

```bash
git add app.py
git add .
git add -A
```

- `git add app.py`：添加指定文件。
- `git add .`：添加当前目录下的变更。
- `git add -A`：添加整个 repository 的变更。

### 2. Important: Repeated git add

我的理解：

**git add 是把当前 Working Directory 的文件快照放进 Staging Area。**

比如：

1. 修改 app.py → V1
2. `git add .`
3. 再修改 app.py → V2
4. `git add .`

那么 V2 就会覆盖之前 staged 的 V1。

不会因为修改了已经 staged 的内容而产生 conflict。

## Chapter 4 — Commit

### 1. git commit

把 Staging Area 的内容保存为一个新的 commit。

```bash
git commit -m "Initial project setup"
```

**Commit = 保存一个本地版本。**

注意：只提交 Staging Area 里的内容，不会自动提交尚未 staged 的修改。

### 2. git log

查看 Commit History。

```bash
git log
git log --oneline
git log --oneline --graph
```

- `git log`：完整历史。
- `--oneline`：一行显示一个 commit。
- `--graph`：图形化显示历史和分支关系。

## Chapter 5 — Diff

### 1. git diff

```bash
git diff
```

比较：

**Current Working Directory vs Staging Area**

查看还没有 staged 的修改。

### 2. git diff --staged

```bash
git diff --staged
```

比较：

**Staging Area vs Committed Repository (HEAD)**

查看已经 staged、准备 commit 的内容。

### 3. My understanding

| Command | 我的理解 |
|---|---|
| `git diff` | 当前工作区和 staging area 对比 |
| `git diff --staged` | staging area 和上次 commit 的 repository 对比 |

### 4. Important

假设：

- V1 已经 staged。
- 后来又修改成 V2。

此时：
- `git diff` 显示 V2 相对 V1 的修改。
- `git diff --staged` 显示 V1 相对上次 commit 的修改。

Commit 只会提交 staged 的 V1，不会提交 V2。

## Chapter 6 — Restore

### 1. git restore

```bash
git restore app.py
```

撤销尚未 staged 的修改。

### 2. git restore --staged

```bash
git restore --staged app.py
```

取消 staged 状态，但保留本地代码修改。

### 3. Difference

| Command | 效果 |
|---|---|
| `git restore app.py` | 丢弃 unstaged 修改 |
| `git restore --staged app.py` | 取消 staged，保留代码 |

## Chapter 7 — Reset & Revert

### 1. git reset --soft

```bash
git reset --soft HEAD~1
```

撤销最近一次 commit：

- HEAD 回退一个 commit。
- Staging Area 保留。
- Working Directory 保留。

适合：commit 了，但想重新修改代码、重新提交。

### 2. git reset --mixed

```bash
git reset HEAD~1
```

- HEAD 回退。
- Staging Area 回退。
- Working Directory 保留。

也就是撤销 commit，但代码还在，而且变成 unstaged。

### 3. git reset --hard

```bash
git reset --hard HEAD~1
```

- HEAD 回退。
- Staging Area 回退。
- Working Directory 也回退。

代码修改也会被丢弃。危险操作。

### 4. git revert

```bash
git revert HEAD
```

不删除原来的 commit，而是创建一个新的 commit，反向撤销之前的修改。

### 5. Reset vs Revert

- `reset`：回退 HEAD，改变当前 branch 的历史。
- `revert`：保留原来的历史，新增一个反向 commit。

我的理解：

**本地还没 push 的 commit，可以考虑 reset；已经 push、与其他人共享的 commit，通常使用 revert。**

## Chapter 8 — Daily Workflow

个人本地开发的基本流程：

```bash
git status
git add .
git diff --staged
git commit -m "Add feature"
git log --oneline
```

### Commit vs Push

| Command | 含义 |
|---|---|
| `git add` | 选择准备提交的修改 |
| `git commit` | 保存到本地 Repository |
| `git push` | 上传到 Remote Repository |

**Commit 不等于 Push。**

没有 push，commit 也已经保存在本地了。

---


## Chapter 9 — Branching

### 1. Create a Branch

```bash
git branch name
```
创建 `name` Branch，但仍然留在当前 Branch。

### 2. Switch Branch

```bash
git switch name
```
从当前 Branch 切换到已经存在的 `name` Branch。

### 3. Create and Switch

```bash
git switch -c name
```
创建 `name` Branch，并立即切换过去。

`-c` = Create。

### 4. List Branches

```bash
git branch
```
查看所有 Local Branches。

`*` 表示当前所在的 Branch。

### 5. What Is a Branch?

**A Branch is a lightweight pointer to a Commit.**

Branch 不是复制一份完整的 Project，而是一个指向 Commit 的 Pointer。

例如，当前只有一个 Branch：

```text
C1 → C2 → C3
          ↑
         main
```

执行：

```bash
git switch -c feature
```

Git 创建一个新的 Pointer：

```text
C1 → C2 → C3
          ↑
         main
          ↑
        feature
```

两个 Branch 最初指向同一个 Commit。

之后在 `feature` 上修改代码并 Commit：

```text
C1 → C2 → C3 → C4
          ↑     ↑
         main feature
```

现在：
- `main` 指向 C3。
- `feature` 指向 C4。
- 两个 Branch 可以独立开发。

切换 Branch 时，Git 会根据目标 Commit 更新 Working Directory 中的文件，让你看到对应版本的代码。

## Chapter 10 — Merging

### 1. `git merge`

Merge another branch into the **current branch**.

```bash
git switch feature
git merge main
```

This merges `main` into `feature`.

### 2. Fast-forward

When the current branch has no new commits since the branches split, Git can simply move its pointer forward.

```text
C1 ── C2 ── C3
      main   feature
```

`main` is behind `feature`. No independent commit exists on `main`.

- Git moves `main` from `C2` to `C3`.
- No merge commit is needed.
- No three-way comparison is needed.

### 3. Three-way merge

When both branches have made their own commits after a common commit, their histories diverge (**分叉**).

```text
       C3 ── main
      /
C1 ── C2
      \
       C4 ── feature
```

- `C2` = Base (common ancestor)
- `C3` = Ours (current branch)
- `C4` = Theirs (branch being merged)

These are independent commits: neither branch contains the other's new commit.

Git compares all three versions and creates a **merge commit** that combines the changes.

Important: A three-way merge does NOT necessarily cause a conflict. Git can merge the changes automatically if they are compatible.

### 4. Merge conflict

A merge conflict happens when Git cannot automatically determine how to combine changes.

Example:
- `main` deletes a function.
- `feature` keeps that function and modifies it.

Git cannot decide which result is intended.

Conflict markers:

```python
<<<<<<< HEAD
# Ours: current branch
=======
# Theirs: branch being merged
>>>>>>> feature
```

Resolve the conflict manually, then:

```bash
git add app.py
git commit
```

Useful commands:

```bash
git merge --abort  # Abort an ongoing merge
git status         # Check merge status
git show <commit>  # Inspect a commit
```

**Remember:**
- Fast-forward: only one branch has advanced → move the pointer.
- Three-way merge: both branches have advanced independently → compare Base, Ours and Theirs.
- Merge conflict: Git cannot automatically reconcile the changes.

A branch split does not automatically mean a conflict.

## Chapter 11 — Remote Repository

### 1. Local vs Remote

- **Local Repository**: Git repository on your computer.
- **Remote Repository**: Git repository hosted elsewhere (e.g. GitHub).

A `commit` saves changes locally. It does NOT automatically upload them to GitHub.

### 2. `git remote`

Manage connections to remote repositories.

```bash
git remote -v
```

Shows configured remote repositories and their URLs.

`origin` is the conventional default name for a remote repository.

```bash
git remote add origin <URL>
```

Connect your local repository to a remote repository.

### 3. `git fetch`

Download new commits and references from the remote repository.

```bash
git fetch origin
```

- Updates remote-tracking branches, e.g. `origin/main`.
- Does NOT modify your current branch.
- Does NOT modify your Working Directory.

**Important distinction:**

- `main` = your local branch.
- `origin/main` = your local record of the remote `main` branch.
- `git fetch` updates that record.

### 4. `git pull`

Fetch remote changes and integrate them into the current local branch.

```bash
git pull
```

Conceptually:

```bash
git fetch
git merge
```

`git pull` commonly performs a fetch followed by a merge (unless configured to rebase).

**You can switch branches first, then pull:**

```bash
git switch feature
git pull
```

This pulls updates into your local `feature` branch from its configured upstream branch (usually `origin/feature`).

- `git pull` uses the upstream of the **current branch** by default.
- It does NOT automatically pull from `origin/main`.
- Your local branch needs an upstream tracking relationship.

### 5. Upstream Branch

An upstream branch is the remote branch that your local branch tracks.

Example:

```text
Local                  Remote
feature  ────────────→  origin/feature
main     ────────────→  origin/main
```

Set upstream when pushing a new branch for the first time:

```bash
git push -u origin feature
```

Or configure it manually:

```bash
git branch --set-upstream-to=origin/feature feature
```

After that, while on `feature`, you can simply use:

```bash
git pull
git push
```

### 6. `git push`

Upload local commits to the remote repository.

```bash
git push origin main
```

Pushes your local `main` branch to the remote `main` branch.

For a new feature branch:

```bash
git push -u origin feature
```

`-u` sets the upstream tracking relationship, so subsequent pushes can simply use `git push`.

### Remember

| Command | Purpose |
|---|---|
| `git fetch` | Download remote updates, without integrating them |
| `git pull` | Download and integrate remote updates |
| `git push` | Upload local commits to remote |

**Typical workflow:**

```bash
git fetch origin
git switch feature
git merge origin/main

# Work on your feature...

git add .
git commit -m "Add feature"
git push origin feature
```

Then create a **Pull Request (PR)** on GitHub to propose merging `feature` into `main`.

## Chapter 12 — GitHub Collaboration

### 1. Clone vs Fork

**Clone** = Copy a remote repository to your local computer.

```bash
git clone <URL>
```

- Creates a local repository.
- Automatically configures the original remote as `origin`.
- You get the project and its Git history.

**Fork** = Create your own GitHub copy of someone else's repository.

- Creates a separate repository under your GitHub account.
- You can push changes to your fork.
- Useful when you don't have write access to the original repository.

Typical workflow:

```text
Original Repository
       |
      Fork
       |
  Your GitHub Fork
       |
      Clone
       |
  Your Local Repository
```

### 2. Feature Branch

Create a separate branch for a new feature or task.

```bash
git switch -c feature/login
```

- Keeps your work separate from `main`.
- Allows multiple developers to work on different features.
- Makes changes easier to review.

**Rule of thumb:** One feature or task = one feature branch.

### 3. Pull Request (PR)

A Pull Request proposes merging changes from one branch into another.

Example:

```text
feature/login  ──→  main
```

Typical workflow:

1. Create a feature branch.
2. Implement your changes.
3. Commit your changes.
4. Push your branch to GitHub.
5. Open a Pull Request.
6. Review and merge the PR.

```bash
git switch -c feature/login
git add .
git commit -m "Add login feature"
git push -u origin feature/login
```

Then open a PR on GitHub.

**Important:** A Pull Request does NOT automatically merge code. It is a request to review and integrate changes.

### 4. Code Review

Other developers inspect your proposed changes before merging.

They may check:

- **Correctness** — Does the code work?
- **Readability** — Is the code understandable?
- **Maintainability** — Is it easy to modify later?
- **Testing** — Are the changes properly tested?

Reviewers can:

- Approve the PR.
- Request changes.
- Leave comments or suggestions.

After required approvals and checks, the PR can be merged.

### Remember

```text
Fork / Clone
     ↓
Feature Branch
     ↓
Implement & Commit
     ↓
Push to GitHub
     ↓
Pull Request
     ↓
Code Review
     ↓
Merge into main
```

- **Fork** = Your own GitHub copy of someone else's repository.
- **Clone** = Download a repository to your local computer.
- **Feature Branch** = Isolated workspace for a task.
- **Pull Request** = Propose changes for integration.
- **Code Review** = Review changes before merging.

## Chapter 13 — Advanced Git
- `git stash`
- `git rebase`
- `git cherry-pick`
- `git reflog`

## Chapter 14 — Git Best Practices

### 1. Commit Conventions

Write clear and meaningful commit messages.

A common convention is **Conventional Commits**:

```text
feat: add login functionality
fix: resolve authentication bug
docs: update README
refactor: simplify user service
test: add login unit tests
chore: update dependencies
```

Common prefixes:

| Prefix | Meaning |
|---|---|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation |
| `refactor` | Code restructuring |
| `test` | Add or modify tests |
| `chore` | Maintenance tasks |

**Rule:** One commit should ideally represent one logical change.

### 2. `.gitignore`

Specifies files and directories Git should ignore.

Example `.gitignore`:

```gitignore
# Python
__pycache__/
*.pyc
.venv/

# Environment variables
.env
.env.*

# IDE
.vscode/

# Dependencies
node_modules/
```

Important:
- Git ignores matching untracked files.
- `.gitignore` does NOT automatically stop tracking files already committed or staged.
- To stop tracking a file but keep it locally:

```bash
git rm --cached .env
```

Then commit the change.

### 3. Branch Naming

Use descriptive and consistent branch names.

Examples:

```text
feature/user-authentication
feature/dashboard
fix/login-error
bugfix/payment-validation
docs/update-readme
```

Common prefixes:

| Prefix | Purpose |
|---|---|
| `feature/` | New functionality |
| `fix/` | Bug fixes |
| `bugfix/` | Bug fixes |
| `docs/` | Documentation |
| `refactor/` | Code restructuring |

**Rule:** Use lowercase, hyphens, and names that describe the task.

### 4. Secrets Management

Never commit sensitive information to Git.

Examples of secrets:

- API keys
- Database passwords
- Access tokens
- Private keys
- Credentials

Use environment variables instead.

Example `.env`:

```env
API_KEY=your_secret_key
DATABASE_URL=your_database_url
```

Read them in Python:

```python
import os

api_key = os.getenv("API_KEY")
```

Add `.env` to `.gitignore`.

Commit a `.env.example` containing only placeholder values:

```env
API_KEY=
DATABASE_URL=
```

**Important:**
- `.gitignore` prevents future accidental tracking; it does NOT erase secrets from Git history.
- If a secret is exposed, revoke or rotate it immediately.
- Removing the secret from the latest commit alone is not sufficient.

### Remember

- **Commits:** Small, logical, descriptive changes.
- **`.gitignore`:** Keep generated files and local configuration out of Git.
- **Branch naming:** Consistent and descriptive.
- **Secrets:** Never store credentials in the repository.

## Chapter 15 — CI/CD
- GitHub Actions
- Workflow YAML
- Automated Testing
- Build & Deployment

**Learning status:** Chapters 1–8 covered.