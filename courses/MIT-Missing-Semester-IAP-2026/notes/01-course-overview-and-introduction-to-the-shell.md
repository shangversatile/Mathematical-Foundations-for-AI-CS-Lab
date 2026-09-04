# Lecture 1 — Course Overview + Introduction to the Shell

Date: 2026-01-12
Course: The Missing Semester of Your CS Education — IAP 2026
Status: Learning

## Official Sources

- Official Lecture 1 page: <https://missing.csail.mit.edu/2026/course-shell/>
- Official GitHub source: <https://github.com/missing-semester/missing-semester/blob/master/_2026/course-shell.md>
- Official video: <https://www.youtube.com/watch?v=MSgoeuMqUmU>
- Official IAP 2026 lectures: <https://missing.csail.mit.edu/2026/>

These notes are reorganized Chinese study notes plus repository-specific research workflow connections. They do not reproduce the official notes line by line.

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

### `sed`

- Input: text stream
- Transformation: stream editing, substitution, deletion, selection
- Output: transformed text stream
- Typical composition:

```bash
grep "loss" train.log | sed 's/loss=//'
```

### `find`

- Input: filesystem root plus predicates
- Transformation: locate filesystem objects
- Output: paths
- Typical composition:

```bash
find results -type f -name "*.log"
```

### `awk`

- Input: structured text records
- Transformation: field extraction, filtering, aggregation
- Output: transformed records or summaries
- Typical composition:

```bash
grep "accuracy" train.log | awk '{print $NF}'
```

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

## 21. Common Misunderstandings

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

## 22. Self-Check Questions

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

## 23. Exercises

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

## 24. Notes to Deepen Later

后续需要根据真实练习补充：

- Bash single quotes、double quotes、ANSI quotes 的实验对比；
- glob expansion 在无匹配时的行为；
- `xargs` 与 whitespace / null-separated paths 的安全问题；
- `curl`、`jq`、`awk` 在 structured data workflow 中的边界；
- ShellCheck 的常见 warning；
- WSL 中文路径、Windows 路径和 Linux 路径的互操作问题；
- stderr 与 logging framework 的关系；
- when to replace Bash with Python in research pipelines。
