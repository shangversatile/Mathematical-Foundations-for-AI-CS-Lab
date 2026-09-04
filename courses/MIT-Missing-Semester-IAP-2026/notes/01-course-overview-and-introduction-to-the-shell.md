# Lecture 1 — Course Overview + Introduction to the Shell

Date: 2026-01-12
Course: The Missing Semester of Your CS Education — IAP 2026
Status: Notes complete; exercises pending

## Official Sources

- Official Lecture 1 page: <https://missing.csail.mit.edu/2026/course-shell/>
- Official GitHub source: <https://github.com/missing-semester/missing-semester/blob/master/_2026/course-shell.md>
- Official video: <https://www.youtube.com/watch?v=MSgoeuMqUmU>
- Official IAP 2026 lectures: <https://missing.csail.mit.edu/2026/>
- GNU Bash manual — Redirections: <https://www.gnu.org/software/bash/manual/html_node/Redirections.html>
- GNU Bash manual — Pattern Matching: <https://www.gnu.org/software/bash/manual/html_node/Pattern-Matching.html>
- GNU Bash manual — Quoting: <https://www.gnu.org/software/bash/manual/html_node/Quoting.html>
- GNU Bash manual — Exit Status: <https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html>
- GNU Bash manual — Conditional Expressions: <https://www.gnu.org/software/bash/manual/html_node/Bash-Conditional-Expressions.html>
- GNU Bash manual — The Set Builtin: <https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html>
- GNU Bash manual — Command Substitution: <https://www.gnu.org/software/bash/manual/html_node/Command-Substitution.html>
- GNU Bash manual — Special Parameters: <https://www.gnu.org/software/bash/manual/html_node/Special-Parameters.html>

These notes are reorganized Chinese study notes plus repository-specific research workflow connections. They do not reproduce the official notes line by line.

## Completion Boundary

本文件是 Lecture 1 的主笔记完成版。完成的含义是：

- 官方 Lecture 1 notes 的主题链条已经覆盖；
- 官方 exercises 的考察点已经映射到练习入口；
- 每个核心 command 都按语义、输入、输出、组合方式和危险边界来解释；
- Windows host maintenance shell 与 WSL / Linux course learning shell 已区分；
- repository-specific research workflow connection 已单独标记；
- systems concepts 只建立入口，不提前展开成完整 OS 课程。

本文件不包含完整 exercise 答案。练习答案应在用户实际动手后逐步补入 [selected exercises](../exercises/selected-exercises.md) 或后续 lecture note revision。

## 1. Why This Lecture Matters

GUI 通常提供预定义操作：点击按钮、选择菜单、拖拽文件。这对日常使用足够，但不适合大规模、可复现、可组合的研究工作流。

Shell 提供的是另一种接口：

```text
program
+
arguments
+
streams
+
composition
+
automation
```

这意味着用户不是只能执行软件作者预先设计好的动作，而是可以把已有程序连接成新的计算过程。

对 ML / AI research，未来大量任务会形如：

```text
下载数据
→ 解压
→ 筛选
→ 训练
→ 保存日志
→ 提取指标
→ 排序
→ 汇总
```

如果这些步骤全部靠手工点击，就很难复现、很难记录、很难 debug，也很难交给远程服务器或自动化系统执行。Lecture 1 的目标不是让人背命令，而是建立从 GUI 到 shell automation 的计算系统模型。

### Official Course Motivation

官方 Lecture 1 的课程动机可以压缩成三点：

1. 计算机擅长处理重复任务，但很多学生只把这种能力用于程序内部的计算，没有把它用于“自己如何使用计算机”。
2. 真实 CS / research work 依赖大量工具；如果只靠少数记熟的命令和网上复制粘贴，就会缺少可迁移的理解。
3. 本课程希望训练学生主动掌握工具、组合工具、探索工具，最终把工具变成自己工作流的一部分。

这解释了为什么这门课叫 Missing Semester。它不是在补一门理论课，而是在补大多数 CS 课程默认学生自己学会的工具层。

### Official Class Structure

官方 IAP 2026 版本是一门 not-for-credit class，共九次约 1 小时 lecture。每次 lecture 围绕一个特定工具主题，彼此相对独立，但后续 lecture 会默认已经掌握前面内容。

课程提供 online notes 和 exercises。课堂演示不一定完全写入 notes，因此笔记应同时尊重官方 notes，也要留出“看视频后补充 demo 细节”的空间。

本仓库采用的学习策略：

```text
official notes
     ↓
video / demo observation
     ↓
hands-on exercise
     ↓
Chinese conceptual reconstruction
     ↓
research workflow connection
```

因此，本文件不是官方讲义翻译，而是基于官方材料的学习重构。

## 2. Mental Model: Terminal, Shell, Program, Process

初学者最容易把 terminal、shell 和 Bash 混成一个东西。必须先区分它们。

### Terminal

Terminal 负责：

- 显示文本；
- 接收键盘输入；
- 与 shell 交互；
- 管理一个交互窗口或会话。

Terminal 不是 shell 本身。它更像一个输入输出界面。

### Shell

Shell 解释用户输入的命令，并请求 operating system 启动程序。常见 shell 包括：

- `bash`；
- `zsh`；
- `fish`；
- `PowerShell`。

Missing Semester 主要使用 Unix shell / bash-like semantics。Windows 下的 PowerShell 可以用于维护这个 Git 仓库，但它不是本课程练习的主要环境。

### Program

Program 是实际被执行的程序，例如：

```bash
ls
grep
find
python
git
```

用户输入命令后，shell 会先解析命令行，再定位程序，再请求 OS 创建运行中的 process。

### Process

Process 是正在运行的程序实例。它有自己的状态，例如：

- current working directory；
- environment variables；
- open file descriptors；
- exit status；
- permissions context；
- command-line arguments。

Shell 本身也是一个 process。由 shell 启动的普通程序通常是 child process。

### Prompt

打开 terminal 后看到的提示符通常会包含机器名、当前目录和用户状态。例如官方 notes 用类似形式展示 prompt：

```bash
missing:~$
```

可以读成：

```text
machine name: current working directory + prompt marker
```

其中 `~` 表示 home directory。普通用户的 prompt 常见结尾是 `$`；root user 的 prompt 常见结尾是 `#`。不要把这个 `$` 与 shell variable syntax 混淆：prompt 里的 `$` 是提示符的一部分，`$PATH` 中的 `$` 是变量展开语法。

### From Command Line to Process

当用户输入：

```bash
date
```

shell 做的事情不是“自己计算日期”，而是：

```text
read command line
      ↓
parse command name
      ↓
resolve executable
      ↓
ask OS to start a process
      ↓
connect process streams
      ↓
wait / display result
```

`echo hello` 同理。`echo` 是 command name，`hello` 是 argument。shell 通常把 command line 按 whitespace 分裂，但 quoting、escaping、variables、glob 和 command substitution 会在传给 program 前先由 shell 处理。

### Conceptual Map

```text
                    Terminal
                       │
                       ▼
                     Shell
                       │
               parse command line
                       │
        ┌──────────────┴──────────────┐
        ▼                             ▼
   shell builtin                   program
      cd                              │
                                      ▼
                                  process
                                      │
                     ┌────────────────┼──────────────┐
                     ▼                ▼              ▼
                   stdin            stdout         stderr
                                      │
                                      ▼
                                     pipe
                                      │
                                      ▼
                                another program
```

## 3. Windows / Linux / WSL

用户当前主要使用 Windows。仓库维护时使用 PowerShell 是正常的：

```text
Host maintenance shell:
PowerShell
```

但 Missing Semester Lecture 1 的练习环境应使用 Unix shell，例如 Bash 或 Zsh。Windows 原生的：

```text
cmd.exe
PowerShell
```

不是这门课的主要实验环境。官方 Lecture 1 对 Windows 用户推荐使用 WSL 或 Linux virtual machine。

可以把关系理解为：

```text
Windows
│
├── PowerShell
│
└── WSL
     │
     └── Linux userspace
          │
          └── Bash
```

WSL 不是简单地“在 Windows 上安装另一个桌面 Linux”。更准确地说，它提供 Linux-compatible 用户空间和 Unix 命令环境，让用户可以运行 Bash、GNU utilities、Linux filesystem conventions 和许多 Linux command-line tools。具体底层架构，包括 system calls、kernel boundary、filesystem integration 等，留到未来 operating systems 学习时展开。

### Practical Rule for This Repository

本仓库维护可以继续使用：

```powershell
git status
git diff
git commit
```

这些是 host maintenance actions。

课程练习应在 WSL / Linux 的 Bash 或 Zsh 中做，例如：

```bash
echo $SHELL
pwd
ls -l /
```

这一区分很重要。PowerShell 也很强，但它的语言和 pipeline model 与 Bash 不同。本轮笔记学习的是 Unix shell mental model，不能把 PowerShell 行为直接套入 Bash。

## 4. Filesystem and Navigation

Shell 工作的核心对象之一是 filesystem。

常用导航命令：

```bash
pwd
cd
ls
```

它们不是要背成：

```text
pwd = print working directory
cd = change directory
ls = list
```

更重要的是理解它们暴露的 filesystem model。

### Root, Home, Current Directory

Unix-like filesystem 有一个 root：

```bash
/
```

用户 home directory 通常写作：

```bash
~
```

当前目录：

```bash
.
```

父目录：

```bash
..
```

Absolute path 从 root 开始：

```bash
/home/bohan/projects/train.py
```

Relative path 以当前 working directory 为参照：

```bash
../data/raw.csv
```

### `pwd` and `$PWD`

如果不知道当前在哪个目录，使用：

```bash
pwd
echo $PWD
```

`pwd` 是 command；`$PWD` 是 environment / shell variable 中记录的当前路径。二者通常给出同一个 working directory，但概念上一个是 program / builtin 输出，一个是 variable expansion。

很多 command 如果没有显式传入 path，就默认作用在 current working directory。例如：

```bash
ls
find .
grep -r "TODO"
```

这也是为什么危险命令执行前必须先问：

```text
当前 working directory 是哪里？
```

### `.` and `..` Are Path Components

路径中的 `.` 和 `..` 不是 shell 装饰，而是 filesystem navigation 中的特殊 path components：

```text
.   → current directory
..  → parent directory
```

因此下面这类路径虽然看起来绕，但最终仍然可以归约：

```bash
/bin/../bin/./ls
```

理解这一点有助于读懂 build scripts、relative imports、data path 和 experiment output path。

### Current Working Directory Is Process State

Current working directory 是进程状态的一部分。shell 运行时有自己的 current working directory，普通 child process 也有自己的 current working directory。

这解释了官方练习中的关键问题：为什么 `cd` 必须是 shell builtin？

如果 `cd` 是普通 child process：

```text
shell
 └── cd process
```

那么 child process 即使改变了自己的 working directory，也只影响 child 自己。child 退出后，parent shell 的 working directory 不会改变。

因此实际需要的是：

```text
shell builtin cd
        ↓
modify shell process state
```

Systems connection — to deepen later：

这连接到 future OS 中的 parent / child process model、process isolation、process state、`fork`、`exec` 和 system calls。这里先只建立操作直觉，不展开完整 OS 理论。

## 5. Command Parsing and Arguments

看一个最简单的命令：

```bash
echo hello
```

它的结构是：

```text
command + arguments
```

其中：

- `echo` 是 command name；
- `hello` 是传给 program 的 argument。

更复杂一点：

```bash
find ~/Downloads -type f -name "*.zip"
```

这里至少包含：

- program：`find`；
- path argument：`~/Downloads`；
- option / predicate：`-type f`；
- name pattern：`-name "*.zip"`；
- shell expansion：`~` 通常由 shell 扩展为 home directory；
- quoting：`"*.zip"` 防止当前 shell 过早展开 glob。

关键模型：

```text
raw command line
      ↓
shell parsing / expansion
      ↓
argument vector
      ↓
program execution
```

Program 接收到的通常不是原始字符串，而是 shell 解析后的 arguments。很多 shell 错误来自混淆了“shell 看见什么”和“program 实际收到什么”。

### Options, Arguments, and Program Responsibility

Shell 通常只负责把 command line 解析成 argument vector。一个 token 是 option 还是普通 argument，最终通常由 program 自己解释。

例如：

```bash
ls -l /
```

可以理解为：

```text
program: ls
arguments:
  - -l
  - /
```

`-l` 的含义不是 shell 规定的，而是 `ls` 这个 program 规定的。类似地：

```bash
python train.py --epochs 10
```

可以理解为：

```text
program: python
arguments:
  - train.py
  - --epochs
  - 10
```

`--epochs` 是否存在、如何解释、是否报错，取决于 Python 脚本或其参数解析逻辑。

### Shell Expansion Happens Before Program Execution

典型 expansion 包括：

- tilde expansion：`~`；
- variable expansion：`$PATH`；
- glob expansion：`*.txt`；
- command substitution：`$(date +%F)`；
- brace expansion：`{a,b,c}`。

这解释了一个重要差别：

```bash
ls *.txt
ls "*.txt"
```

第一行中 `*.txt` 可能先被 shell 展开为多个 matching paths；第二行中 `"*.txt"` 通常作为字面字符串传给 `ls`。如果一个命令行为异常，第一步常常是弄清楚：错误来自 shell expansion，还是来自 program 自己的解释。

## 6. Quoting and Escaping

Whitespace 在 shell 中通常用于分隔 arguments。因此文件名或字符串中包含空格时，需要 quoting 或 escaping。

三种常见写法：

```bash
"My Photos"
'My Photos'
My\ Photos
```

它们都能把 `My Photos` 作为一个 argument 传给程序，但语义并不完全相同。

### Double Quotes

Double quotes 保留字符串整体，避免 whitespace 分裂，同时仍允许某些 expansion，例如 variable expansion：

```bash
name=Alice
echo "hello $name"
```

### Single Quotes

Single quotes 更强：其中大部分 shell expansion 不会发生。

```bash
name=Alice
echo 'hello $name'
```

这里 `$name` 会被当作普通文本。

### Backslash Escaping

Backslash 可以转义紧随其后的特殊字符：

```bash
My\ Photos
```

核心不是记规则表，而是建立分层模型：

```text
shell syntax
      ↓
arguments passed to program
      ↓
program-specific interpretation
```

官方练习还要求比较 single quotes、double quotes 和 ANSI quotes。ANSI quotes 的 corner cases 不在本轮笔记展开；后续做练习时再补充具体实验结果。

### ANSI Quotes

Bash 支持 ANSI-C quoting：

```bash
$'line1\nline2'
```

它允许用 escape sequence 表达特殊字符，例如 newline。Lecture 1 练习要求比较 single quotes、double quotes 和 ANSI quotes，是为了让学生看到：

```text
同一段文本
      ↓
不同 quoting strategy
      ↓
不同 shell expansion / escape behavior
      ↓
program receives different arguments
```

当前阶段记住原则即可：

- 需要完全 literal：优先考虑 single quotes；
- 需要变量展开但保留空格：使用 double quotes；
- 需要表达 `\n` 等 escape sequence：实验 ANSI quotes；
- 处理路径变量时，优先写成 `"$path"`，避免 whitespace splitting。

## 7. Environment Variables and `PATH`

环境变量是 process environment 的一部分。常见例子：

```bash
echo $PATH
which echo
```

当用户输入：

```bash
python
```

shell 不会凭空知道 Python 在哪里。它会按照 `PATH` 中记录的目录顺序查找 executable。

模型：

```text
command name
     ↓
PATH search
     ↓
executable path
     ↓
OS executes program
```

`PATH` 不是一个文件夹，而是一个 environment variable。它的值通常包含多个目录，shell 按顺序搜索。

### `which` and Explicit Executable Paths

可以用 `which` 检查某个 command name 会解析到哪里：

```bash
which echo
which python
```

如果直接给出 executable path，就可以绕过 `PATH` search：

```bash
/bin/echo hello
```

这对研究环境很关键。调试 Python / CUDA / conda 问题时，不要只问“Python 安装了吗”，还要问：

```text
当前 shell 找到的是哪个 executable？
这个 executable 属于哪个 environment？
这个 environment 的 packages 与我运行脚本时一致吗？
```

### Executable Permission

Shell 找到文件后，还需要该文件可执行。否则会出现 permission 相关错误。

这与后面的脚本练习连接：

```bash
chmod +x check.sh
./check.sh
```

`PATH` 决定“去哪里找”；executable permission 决定“这个文件是否允许作为程序执行”。

这会连接到未来非常常见的研究环境问题：

```text
python: command not found
pip installs package but python cannot import it
wrong python executable
conda / venv environment confusion
CUDA executable/path issues
```

本讲不提前展开 Python environment、conda、venv、CUDA linking 的细节。这里只建立一个基本判断：当命令名字、环境变量和 executable path 混乱时，很多“包安装失败”或“运行错版本”的问题会表面上像 Python 问题，实质上是 environment / `PATH` 问题。

## 8. Manuals and Self-Learning

Missing Semester 的重要目标之一是摆脱“魔法咒语式”使用命令。

遇到未知命令时，应建立：

```text
unknown command
→ inspect help
→ understand options
→ test safely
→ compose
```

常用入口：

```bash
man ls
ls --help
tldr tar
```

`man` 通常给出更完整、更正式的 manual。`--help` 常用于快速查看某个命令支持的 options。`tldr` 更偏向例子驱动，适合快速上手，但不能替代 manual。

### Help Is Part of the Workflow

对本课程来说，查 help 不是“不会所以查”，而是标准工作流的一部分。一个成熟的命令行使用者遇到新工具时通常会：

```text
run with --help
      ↓
identify input/output contract
      ↓
test on harmless sample
      ↓
compose with other tools
      ↓
save the stable pattern
```

对 destructive command，还要优先查 official manual 或 authoritative docs。尤其看到这些选项时要停下来：

- recursive；
- force；
- overwrite；
- delete；
- in-place；
- sudo / admin permission；
- execute remote content。

AI / agent connection：

LLM 可以很好地解释 command、生成 shell scripts、debug shell scripts，也可以把过于复杂的 Bash 重写成 Python。但 LLM 不能替代以下检查：

- destructive options；
- official manual；
- current working directory；
- command 修改范围；
- permissions；
- 是否可能覆盖未提交工作。

## 9. Unix Tools as Composable Transformations

Lecture 1 中出现的核心工具包括：

```bash
cat
sort
uniq
head
tail
grep
sed
find
awk
```

不要把它们理解成孤立命令。更好的模型是：

```text
input
  ↓
transformation
  ↓
output
```

### `cat`

- Input: file path or stdin
- Transformation: copy content to stdout
- Output: text or byte stream
- Typical composition:

```bash
cat file.txt | head
```

注意：很多时候 `cat file.txt | command` 可以写成 `command file.txt`。使用 `cat` 的意义不是越多越好，而是理解 stream interface。

### `sort`

- Input: text lines
- Transformation: reorder lines
- Output: sorted text lines
- Typical composition:

```bash
sort names.txt | uniq
```

### `uniq`

- Input: adjacent text lines
- Transformation: collapse or count adjacent duplicates
- Output: deduplicated or counted lines
- Typical composition:

```bash
sort names.txt | uniq -c
```

`uniq` 只处理 adjacent duplicates，因此常与 `sort` 组合。

### `head`

- Input: text stream
- Transformation: keep first part
- Output: prefix of stream
- Typical composition:

```bash
python train.py | head
```

### `tail`

- Input: text stream or file
- Transformation: keep last part, or follow appended output
- Output: suffix or live stream
- Typical composition:

```bash
tail -f train.log
```

### `grep`

- Input: text stream or files
- Transformation: retain matching lines
- Output: filtered text lines
- Typical composition:

```bash
grep "accuracy" train.log
```

`grep` 的 pattern 是 regular expression，而不只是普通 substring。Lecture 1 只建立入口；regular expression 的系统学习会在后续 Code Quality 相关内容中加深。

递归搜索常见形式：

```bash
grep -r "TODO" .
```

在本仓库维护代码或笔记时，`rg` 往往更快、更顺手，但 `grep` 更基础、更可移植。

### `sed`

- Input: text stream
- Transformation: stream editing, substitution, deletion, selection
- Output: transformed text stream
- Typical composition:

```bash
grep "loss" train.log | sed 's/loss=//'
```

`sed -i` 会 in-place 修改文件，危险性高于只把结果输出到 stdout。学习 `sed` 时应优先先不加 `-i` 看输出，确认 transformation 正确后再考虑修改文件。

模型：

```text
without -i:
input file → sed transformation → stdout

with -i:
input file → sed transformation → overwrite original file
```

### `find`

- Input: filesystem root plus predicates
- Transformation: locate filesystem objects
- Output: paths
- Typical composition:

```bash
find results -type f -name "*.log"
```

`find` 的强处是按 filesystem metadata 和 path pattern 定位对象，例如：

```bash
find ~/Downloads -type f -name "*.zip" -mtime +30
find ~ -type f -size +100M
```

它也可以用 `-exec` 对每个匹配路径执行命令：

```bash
find . -name "*.py" -exec grep -l "TODO" {} \;
```

这里：

- `{}` 代表当前匹配到的 path；
- `\;` 表示 `-exec` command 的结束；
- 分号需要 escaping，因为裸 `;` 会被 shell 当作命令分隔符。

### `awk`

- Input: structured text records
- Transformation: field extraction, filtering, aggregation
- Output: transformed records or summaries
- Typical composition:

```bash
grep "accuracy" train.log | awk '{print $NF}'
```

`awk` 更像 records / fields 处理器。默认按 whitespace 切字段：

```bash
awk '{print $2}' file
```

若处理 comma-separated text，可以显式指定分隔符：

```bash
awk -F, '{print $2}' file.csv
```

它可以做 filtering、field manipulation 和 aggregation。进入复杂 CSV / JSON / parquet / array computation 后，应切换到 Python、pandas、polars 或专门工具。

Role distinction：

```text
find
→ locate filesystem objects

grep
→ select text lines

sed
→ transform text streams

awk
→ structured record processing
```

Compositional workflow：

```text
files
 ↓ find
selected files
 ↓ grep
selected lines
 ↓ awk
fields / aggregates
```

这就是 Unix compositional thinking。核心是 small programs + shared stream interface + composition，而不是记住每个工具的所有 options。

### Dissecting the Official SSH Log Pipeline

官方 Lecture 1 展示了一个较复杂的 pipeline，用远程 `ssh` 日志提取常见用户名。本讲不提前学习 SSH 细节，只拆解 pipeline 思维：

```text
remote command
      ↓
text logs
      ↓
grep selects relevant lines
      ↓
sed extracts one field-like pattern
      ↓
sort groups equal names together
      ↓
uniq -c counts adjacent duplicates
      ↓
sort ranks counts
      ↓
tail keeps the largest records
      ↓
awk selects username field
      ↓
paste joins output
```

重点不是记住这条命令，而是看见一种计算结构：

```text
unstructured logs
      ↓
line selection
      ↓
text transformation
      ↓
counting
      ↓
ranking
      ↓
compact report
```

这正是未来处理 training logs、evaluation logs、server logs 和 benchmark outputs 时会反复使用的模式。

## 10. Standard Streams and Redirection

Unix process 通常有三个 standard streams：

```text
stdin  = file descriptor 0
stdout = file descriptor 1
stderr = file descriptor 2
```

它们的意义分别是：

- stdin：输入；
- stdout：正常输出；
- stderr：错误、警告、诊断信息。

Stdout 不是“屏幕”。Stdout 是一个 stream，terminal 只是它可能连接到的 destination。

### Why Separate `stdout` and `stderr`

分离正常输出和错误输出非常重要。比如训练脚本可能正常输出 metrics，也可能把 error、warning、traceback 写到 stderr：

```bash
python train.py > metrics.txt 2> errors.txt
```

逻辑是：

```text
normal output ──────> metrics.txt

errors ─────────────> errors.txt
```

常见 redirection：

```bash
command > output.txt
command >> output.txt
command < input.txt
command 2> errors.txt
command > all.log 2>&1
```

含义：

- `>` 把 stdout 写入文件，会覆盖原文件；
- `>>` 把 stdout 追加到文件末尾；
- `<` 从文件读取 stdin；
- `2>` 把 stderr 写入文件；
- `2>&1` 把 stderr 合并到 stdout 当前指向的位置。

`>` 比 `>>` 更危险，因为它会覆盖已有文件。重要实验目录中使用 redirection 前，要先确认当前目录和目标文件。

### Ordering Matters

Redirection 的顺序有语义。对初学者，先掌握一个安全常用模式：

```bash
python train.py > all.log 2>&1
```

含义是：

```text
stdout → all.log
stderr → current destination of stdout, also all.log
```

而：

```bash
python train.py 2>&1 > all.log
```

含义不同：先把 stderr 指向当时的 stdout，再把 stdout 改到文件。结果可能是 stderr 仍然显示在 terminal，而 stdout 写入文件。

现阶段不深入 file descriptor table，但必须知道 redirection 不是纯文本替换，顺序会影响数据流。

## 11. Pipes and Composition

Pipe 是 Lecture 1 最重要概念之一。

```bash
A | B
```

它不是简单的“先执行 A，再执行 B”。更准确的模型是：

```text
stdout(A)
     │
     ▼
stdin(B)
```

抽象图：

```text
Program A
   |
byte stream
   |
Program B
```

例子：

```bash
cat file.txt | sort | uniq -c
```

数据流是：

```text
file content
     ↓
cat
     ↓ stdout / stdin
sort
     ↓ stdout / stdin
uniq -c
     ↓
counted unique adjacent lines
```

Composable 的力量来自共同接口：

```text
stdin
stdout
stderr
exit status
```

这是一种 interface abstraction。程序内部可以完全不同，但只要遵守 shared stream protocol，就能组合。

ML workflow connection：

```text
training logs
     ↓
grep
     ↓
awk
     ↓
sort
     ↓
summary
```

边界也很重要：复杂数据结构、复杂错误处理、大量状态、嵌套逻辑或大型数值计算出现后，Python 往往比继续堆 shell pipeline 更可靠。

## 12. `tee`

`tee` 解决一个实际问题：

```text
want to see output
+
want to save output
```

命令形态：

```bash
command | tee output.log
```

在 ML 中非常实用：

```bash
python train.py | tee train.log
```

这样可以一边在 terminal 中看到训练输出，一边保存日志。

Research-level caution：

如果程序把错误写入 stderr，仅 pipe stdout 可能并不能捕获全部日志。也就是说：

```bash
python train.py | tee train.log
```

默认只把 stdout 送入 `tee`。若需要同时捕获 stderr，必须明确理解 stream redirection，而不是机械复制命令。

## 13. Shell as a Programming Language

官方 Lecture 1 明确强调：shell 本身是一种 programming language。

它可以包含 variables、conditionals、loops、command substitution、exit status 和 boolean composition。

### Variables

```bash
name=value
echo "$name"
```

注意等号两侧通常不能随意加空格。`name=value` 是赋值；`name = value` 会被 shell 解析成运行名为 `name` 的 command，并把 `=` 和 `value` 当成 arguments。

### Conditionals

```bash
if command; then
    echo "success"
else
    echo "failure"
fi
```

Shell 的 `if` 判断通常基于 command exit status，而不是 Python 那种表达式 truthiness。

### Loops

```bash
for file in *.log
do
    echo "$file"
done
```

这里 `*.log` 是 shell glob expansion。如果当前目录没有匹配文件，不同 shell 或不同设置下行为可能不同。脚本中应谨慎处理。

### Command Substitution

```bash
today=$(date +%F)
echo "$today"
```

`$(command)` 会运行 command，并把 stdout 放回当前命令行的对应位置。

### Exit Status

```bash
echo $?
```

Shell 中 command success 通常是：

```text
exit code 0
```

failure 通常是：

```text
non-zero
```

这与很多编程语言里 `0 = false` 的直觉相反。Shell 中 `0` 代表成功。

### Boolean Composition

```bash
make test && git status
make test || echo "tests failed"
```

含义：

- `A && B`：只有 `A` 成功时才运行 `B`；
- `A || B`：只有 `A` 失败时才运行 `B`。

这对于安全自动化很重要。例如不应该在测试失败后继续发布 artifact。

### `test`, `[ ]`, and `[[ ]]`

Shell conditionals 常配合 `test`：

```bash
test -f file
```

也常写成：

```bash
[ -f file ]
```

`[` 在这里不是普通括号语法，而是 test command 的另一种形式。注意最后的 `]` 也必须作为独立 argument。

Bash 还提供更安全的 builtin：

```bash
[[ -f "$path" ]]
```

当前阶段的实践原则：

- 变量路径优先 quote：`"$path"`；
- 判断文件是否存在用 `-f`；
- 判断目录是否存在用 `-d`；
- Bash script 中优先考虑 `[[ ... ]]`；
- 需要 POSIX shell portability 时再认真区分 `[ ... ]` 与 `[[ ... ]]`。

### Special Parameters

Shell script 可以读取 positional parameters：

```bash
echo "$1"
echo "$2"
```

其中 `$1` 是第一个 argument，`$2` 是第二个 argument。需要传递所有 arguments 时，常见写法是：

```bash
"$@"
```

`"$@"` 会尽量保留每个 argument 的边界，比未加引号的 `$@` 或 `$*` 更适合处理包含空格的路径。

Research workflow connection：

实验脚本常需要接受 dataset、config、seed、output directory 等参数。例如：

```bash
./run_experiment.sh configs/base.yaml 42 results/run-001
```

此时 `$1`、`$2`、`$3` 不是数学变量，而是 shell positional parameters，必须使用 code formatting 记录。

## 14. Shell Scripting and Execution

Shell 命令可以从交互式 terminal 进入，也可以写入 script file。

一个基本脚本：

```bash
#!/bin/bash

echo "hello"
```

第一行是 shebang：

```bash
#!/bin/bash
```

它不是普通意义上的注释。它告诉执行机制应该使用哪个 interpreter 运行这个 script。

模型：

```text
script file
      ↓
shebang
      ↓
interpreter
      ↓
script execution
```

让脚本可以直接执行，通常需要 executable permission：

```bash
chmod +x script.sh
./script.sh
```

其中：

- `chmod +x` 修改 file permission；
- `./script.sh` 明确执行当前目录下的脚本；
- `./` 很重要，因为当前目录通常不在 `PATH` 中。

Systems connection — to deepen later：

这连接到 executable bit、permission model、interpreter dispatch、process creation 和 OS loader。这里先只建立 shell 操作模型。

### Lecture Script Example: Flaky Test Reproduction

官方 Lecture 1 的脚本示例展示了一个真实 debugging pattern：启动 CPU stress，在循环中反复运行测试，直到测试失败，然后输出失败日志末尾。

这个例子涉及几类本讲只建立入口的语法：

- `&`：把 command 放到 background 运行；
- `$!`：上一个 background job 的 process id；
- `LOGFILE="test_runs_$(date +%s).log"`：变量赋值与 command substitution；
- `while command; do ... done`：只要 command 成功就继续循环；
- `> "$LOGFILE" 2>&1`：把 stdout 和 stderr 都保存到日志；
- `((RUN++))`：arithmetic expansion / arithmetic evaluation；
- `kill "$STRESS_PID"`：结束之前启动的 background process；
- `tail -n 20 "$LOGFILE"`：只查看失败日志最后部分。

本仓库不逐行复制官方脚本，而是抽象出它的工程意义：

```text
create stressful condition
      ↓
run test repeatedly
      ↓
capture complete output
      ↓
stop when failure appears
      ↓
show compact diagnostic context
      ↓
preserve full log
```

这与 ML debugging 很接近：有些 failure 只在特定 seed、负载、GPU 状态、数据顺序或并发条件下出现。shell script 可以把“反复运行直到失败”这种工程动作变成可复现过程。

## 15. `set -euo pipefail`

官方 Lecture 1 展示了：

```bash
set -euo pipefail
```

它常用于让 shell script 更早暴露错误。

逐项理解：

```text
-e
command failure → exit

-u
undefined variable → error

-o pipefail
pipeline 中间 command failure
→ pipeline failure
```

### `-e`

如果某个 command 返回 non-zero exit status，脚本通常会退出。这可以避免前一步失败后继续执行危险操作。

### `-u`

访问未定义变量时报错。它可以减少变量名拼错后静默变成空字符串的风险。

### `-o pipefail`

默认情况下，pipeline 的 exit status 往往由最后一个 command 决定。例如：

```bash
A | B
```

如果 `A` 失败但 `B` 成功，整个 pipeline 可能看起来成功。`pipefail` 使 pipeline 中间 command 的失败也能反映到整体失败上。

### Critical Note

`set -euo pipefail` 不是：

```text
加入这一行，Bash script 就绝对安全。
```

Bash error semantics 很复杂。重要脚本仍然需要：

- careful quoting；
- explicit input validation；
- explicit error handling；
- tests；
- ShellCheck；
- review destructive commands；
- 在小样本目录中先试运行。

### What `set -euo pipefail` Does Not Solve

它不能自动解决：

- unquoted variables 导致的 word splitting；
- glob 意外匹配过多文件；
- `rm` / `mv` / `cp` 的目标路径写错；
- pipeline 中程序输出格式变化；
- command substitution 中换行和空格被重新分裂；
- cleanup 逻辑缺失；
- signal interruption 后临时文件未清理；
- 跨平台 Bash / Zsh / POSIX sh 差异；
- Python / conda environment 指向错误。

因此，“严格模式”只是最低限度的 fail-fast guard，不是安全性证明。

## 16. Safe Shell Practices

执行 shell command 前至少检查：

1. current working directory 是哪里；
2. command 会读取什么；
3. command 会修改什么；
4. 修改是否可逆；
5. 是否涉及权限；
6. 是否可能覆盖未提交工作；
7. 是否来自可信来源；
8. 是否需要先在小样本上试运行。

对 AI 生成的命令尤其要谨慎，不要无审查执行：

```bash
rm -rf
sudo ...
curl ... | bash
chmod -R ...
git reset --hard
```

这些命令可能删除文件、提升权限、执行远程代码、改变大量权限或丢弃未提交工作。

GitHub research workflow connection：

在研究仓库中，shell 安全与 Git 状态直接相关。执行会批量修改文件的命令前，先检查：

```bash
git status --short
```

这不是形式主义，而是在保护未提交的实验记录、笔记、数据处理脚本和复现实验状态。

## 17. Shell and Python Boundary

这是本仓库的 research practice extension，不是官方 Lecture 1 原话。

### Shell 适合

- 文件操作；
- 调程序；
- glue code；
- pipeline；
- 简短自动化；
- environment setup；
- experiment launch；
- 简单日志筛选。

### Python 更适合

- 复杂数据结构；
- 大型逻辑；
- 数值计算；
- ML；
- robust error handling；
- reusable modules；
- 复杂 testing；
- structured data processing。

经验性边界：

当 Bash script 开始变得很长、大量嵌套、复杂字符串处理、大量状态、错误处理越来越难看懂时，应考虑迁移到 Python。

官方 Lecture 1 也提醒 Bash 存在大量 gotchas，并建议使用 ShellCheck。实践上，短 shell script 可以粘合工具；复杂系统不应该强行写成 shell。

## 18. AI / Agent Connection

IAP 2026 把 AI-enhanced tooling 融入整个课程，并在第 7 讲专门讨论 Agentic Coding。Lecture 1 层面可以先建立一个基本模型：

```text
LLM reasoning
     ↓
shell tool invocation
     ↓
filesystem / program state
     ↓
observation
     ↓
next action
```

AI agent + shell 是一个非常强大的组合，因为 shell 是真实计算环境的操作接口。Agent 可以：

- 查看文件；
- 运行测试；
- 搜索代码；
- 调用编译器；
- 启动实验；
- 收集日志；
- 根据结果迭代。

但这种能力也放大了风险。Agent 生成 shell command 时，不能只看“看起来像正确命令”，还要检查执行语义、路径、权限、修改范围和可逆性。

因此，shell literacy 是未来安全使用 coding agents 的基础。用户越能理解 command 的 input、output、exit status、side effects 和 failure modes，就越能判断 agent 行为是否可靠。

## 19. ML / AI Research Workflow Connection

未来做时空预测、表示学习或 reliable AI 实验时，一个典型流程可能是：

```text
remote GPU server
       ↓
SSH
       ↓
project directory
       ↓
activate environment
       ↓
launch experiment
       ↓
redirect / tee logs
       ↓
grep metrics
       ↓
aggregate results
       ↓
git commit
```

Lecture 1 暂时主要覆盖：

```text
filesystem
commands
streams
pipes
basic scripts
```

SSH、persistent sessions、environment management、debugging/profiling、Git、packaging 和 code quality 会在后续 lectures 补齐。

一个简化的 Lecture 1 级别实验日志流：

```bash
python train.py > metrics.txt 2> errors.txt
grep "accuracy" metrics.txt | tail
```

更实际一点：

```bash
python train.py 2>&1 | tee train.log
grep "accuracy" train.log | tail
```

这里真正需要理解的是：

- `python train.py` 是 program invocation；
- `2>&1` 合并 stderr 到 stdout；
- `|` 把 byte stream 送给下一个 program；
- `tee` 同时显示和保存；
- `grep` 从日志中选择相关行；
- `tail` 查看最后部分；
- 每一步都可能失败，应关注 exit status。

## 20. Systems Concepts Exposed by the Shell

Lecture 1 自然暴露一些 systems 概念：

- process；
- parent / child；
- environment；
- file descriptor；
- permission；
- executable；
- filesystem；
- interpreter。

Systems connection — to deepen later：

这些概念以后会连接到：

```text
fork
exec
process state
virtual memory
file descriptor table
syscalls
permissions
signals
```

本课程当前只建立直觉入口：用户知道这些现象存在，能解释 `cd`、`PATH`、redirection、pipe、shebang、permission 这些操作背后的最小模型即可。

## 21. Official Exercise Map

官方 Lecture 1 exercises 共 18 个任务，覆盖从环境确认到 pipeline 构造。这里不复制题目原文，只记录每题的学习目标。

| Exercise | Core question | Concept tested | Repository action |
| --- | --- | --- | --- |
| 1 | 当前是不是 Unix shell？ | Bash / Zsh / WSL boundary | 在 WSL / Linux 运行 `echo $SHELL` |
| 2 | `ls -l` 输出是什么意思？ | permissions and metadata | 建立 executable permission 直觉 |
| 3 | glob 如何展开？ | pattern matching before execution | 用临时目录实验 `*.txt`、`?`、`{a,b,c}` |
| 4 | 三类 quoting 有何差别？ | shell parsing and escaping | 比较 literal `$`、`!`、newline |
| 5 | 如何分离 stdout / stderr？ | file descriptors and redirection | 用不存在路径制造 stderr |
| 6 | exit status 如何控制 `&&` / `||`？ | command success as control flow | 写条件创建目录 one-liner |
| 7 | 为什么 `cd` 是 builtin？ | parent / child process state | 用 process state 解释 |
| 8 | 如何写参数化脚本？ | `$1` and conditional test | 写文件存在性检查脚本 |
| 9 | 为什么需要 `chmod +x`？ | executable permission | 比较 `ls -l` 前后变化 |
| 10 | `set -x` 显示什么？ | tracing shell execution | 用简单脚本观察 expansion |
| 11 | 如何用日期生成备份文件名？ | command substitution | 用 `$(date +%Y-%m-%d)` |
| 12 | 如何把固定测试命令参数化？ | `$1`, `$@`, quoting | 修改 flaky-test pattern |
| 13 | 如何找常见文件扩展名？ | `find` / `sed` / `awk` / `sort` / `uniq` | 建立 filesystem-to-summary pipeline |
| 14 | `xargs` 做什么？ | stdin lines to command arguments | 后续补充 `-print0` / `-0` |
| 15 | 如何抓网页并计数？ | `curl`, `grep`, quiet output | 用官方站点做只读实验 |
| 16 | 如何处理 JSON？ | `curl` + `jq` | 先 `jq .` 观察结构 |
| 17 | `awk` 如何按列过滤和重排？ | record / field processing | 用小型 `printf` 样本 |
| 18 | 如何拆解复杂 pipeline？ | compositional debugging | 先拆官方 SSH log pipeline，再迁移到 shell history |

本表的作用是约束后续练习：每次练习必须说明 concept tested，而不是只贴最终命令。

## 22. Common Misunderstandings

### 1. Terminal 就是 shell

错误。Terminal 是交互界面；shell 是解释命令并启动程序的 process。

### 2. Bash 就是 Linux

错误。Bash 是 shell；Linux 是操作系统内核及其生态中的关键部分。Bash 可以运行在许多 Unix-like 环境中。

### 3. PowerShell 和 Bash 只是命令名字不同

错误。二者具有不同语言设计和 pipeline semantics。PowerShell pipeline 传递对象；Unix shell pipeline 主要传递 byte streams / text streams。

### 4. `PATH` 是文件夹

错误。`PATH` 是 environment variable，其中包含多个搜索路径。

### 5. Pipe 就是先后运行两个 command

不充分。核心是 stream composition：前一个 program 的 stdout 连接到后一个 program 的 stdin。

### 6. `cd` 是和 `ls` 一样的普通程序

通常不是。`cd` 必须影响当前 shell process 的 working directory，因此需要是 shell builtin 或由 shell 特殊处理。

### 7. Stdout 就是“屏幕”

错误。Stdout 是 stream；terminal、file、pipe 都可能成为它的 destination。

### 8. Shell command 是应该背下来的

错误。应理解：

```text
interface + semantics + composition
```

记忆会随着练习自然增长，但安全和迁移能力来自模型，而不是背诵。

## 23. Self-Check Questions

这些问题暂不直接给完整答案。答案应随着观看 Lecture 1、动手实验和后续提问逐步补充。

1. Terminal、shell 和 operating system 分别是什么？
2. 输入 `python` 后，shell 如何知道运行哪个 Python？
3. absolute path 与 relative path 的参照系分别是什么？
4. 为什么 `cd` 不能简单实现成一个改变自身目录后立即退出的普通 child process？
5. stdin、stdout、stderr 为什么需要区分？
6. `A | B` 在数据流意义上究竟发生了什么？
7. 为什么 Unix 小工具组合可以产生很强的表达能力？
8. `>` 与 `>>` 的区别是什么？哪个更危险？
9. `set -euo pipefail` 分别解决什么问题，又没有解决什么问题？
10. 什么情况下 shell script 应该改写成 Python？
11. LLM 生成 shell command 时，执行前应该检查什么？
12. 为什么 shell 能被看成未来 coding agent 与真实计算环境之间的重要接口？

## 24. Exercises

Lecture 1 练习入口维护在：

- [Selected exercises](../exercises/selected-exercises.md)

练习目标不是一次性刷完所有题，而是用真实实验验证 mental model：

```text
command syntax
      ↓
process behavior
      ↓
stream behavior
      ↓
failure mode
      ↓
research workflow use
```

## 25. Notes to Deepen Later

后续需要根据真实练习补充：

- Bash single quotes、double quotes、ANSI quotes 的实验对比；
- glob expansion 在无匹配时的行为；
- `xargs` 与 whitespace / null-separated paths 的安全问题；
- `curl`、`jq`、`awk` 在 structured data workflow 中的边界；
- ShellCheck 的常见 warning；
- WSL 中文路径、Windows 路径和 Linux 路径的互操作问题；
- stderr 与 logging framework 的关系；
- when to replace Bash with Python in research pipelines。
