import os


def pack_project(project_dir, output_file, ignore_dirs=None):
    if ignore_dirs is None:
        ignore_dirs = {'.git', '__pycache__', 'venv', '.idea', '.vscode'}

    with open(output_file, 'w', encoding='utf-8') as f:
        # 1. 写入标题和目录结构
        f.write("================================================\n")
        f.write(f"项目名称: {os.path.basename(os.path.abspath(project_dir))}\n")
        f.write("生成日期: 2026年 (当前系统日期)\n")
        f.write("================================================\n\n")
        f.write("项目目录结构:\n")

        tree_str = []

        def build_tree(current_path, prefix=""):
            items = sorted(os.listdir(current_path))
            items = [i for i in items if i not in ignore_dirs]

            for i, item in enumerate(items):
                path = os.path.join(current_path, item)
                is_last = (i == len(items) - 1)
                connector = "└── " if is_last else "├── "

                tree_str.append(f"{prefix}{connector}{item}")

                if os.path.isdir(path):
                    new_prefix = prefix + ("    " if is_last else "│   ")
                    build_tree(path, new_prefix)

        build_tree(project_dir)
        f.write("\n".join(tree_str))
        f.write("\n\n" + "=" * 50 + "\n\n")

        # 2. 遍历并写入所有 .py 文件内容
        for root, dirs, files in os.walk(project_dir):
            # 过滤不需要的目录
            dirs[:] = [d for d in dirs if d not in ignore_dirs]

            for file in sorted(files):
                if file.endswith('.py') and file != os.path.basename(__file__):
                    file_path = os.path.join(root, file)
                    relative_path = os.path.relpath(file_path, project_dir)

                    f.write(f"\n\n{'#' * 60}\n")
                    f.write(f"### 文件路径: {relative_path}\n")
                    f.write(f"{'#' * 60}\n\n")

                    try:
                        with open(file_path, 'r', encoding='utf-8') as py_f:
                            f.write(py_f.read())
                    except Exception as e:
                        f.write(f"读取文件失败: {str(e)}")

                    f.write("\n\n")

    print(f"打包完成！所有代码已保存至: {output_file}")


if __name__ == "__main__":
    # 配置路径：这里修改为你项目的根目录路径
    # 如果脚本放在项目根目录下，直接用 '.' 即可
    PROJECT_ROOT = "."
    OUTPUT_NAME = "project_all_code.txt"

    pack_project(PROJECT_ROOT, OUTPUT_NAME)
