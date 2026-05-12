git 使用方式
1.git status 查看当前git的状态
2.git add 把文件放在待提交区域（staging）
3.git commit 保存一版
常用 git commit -m "做了哪些修改"
例如 git commit -m "新增memory.md文件"
4.git log 查看历史记录
git log --oneline (每条只显示一行，适合快速浏览)
5.`git diff` — 看看具体改了啥

    git diff              # 看工作区 vs staging 的区别（还没 add 的改动）
    git diff --staged     # 看 staging 区 vs 上次提交的区别（已经 add 但还没 co
    mmit 的）
6.`git checkout` — 回滚（撤销改动）

场景 A：文件改了但还没 `git add`，想撤销

    git checkout -- 文件名

示例（假设你改坏了 month1.md）：

    git checkout -- month1.md    # 把 month1.md 恢复到上一次提交的状态

⚠️ 注意：这个操作会丢失未保存的改动，不可恢复
场景 B：已经 `git add` 了，想撤销 staging

    git reset HEAD 文件名

    git reset HEAD month1.md     # 把 month1.md 从 staging 区移出来

文件内容不变，只是不准备提交了。
7. `git reset` — 回滚到之前的某个版本

    git reset --soft HEAD~1      # 撤销最近一次 commit，但保留文件改动
    git reset --hard HEAD~1      # 撤销最近一次 commit，文件也回到之前的样子

- HEAD 表示当前最新提交
- HEAD~1 表示前 1 个版本，HEAD~2 前 2 个版本
- --soft：温和回滚，改动保留，你还可以重新提交
- --hard：暴力回滚，改动全部丢失，慎用