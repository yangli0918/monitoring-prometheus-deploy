from flask import Flask, render_template, request, redirect, url_for
import subprocess
import logging

app = Flask(__name__)

# 配置日志记录
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

def run_ansible_playbook(server_ip, username, password, data_dir, host_role, remote_host):
    """
    运行 Ansible Playbook
    """
    try:
        # 构建 Ansible 命令
        ansible_command = [
            'ansible-playbook',
            'ansible/deploy_prometheus.yaml',
            '-i', f'{server_ip},',
            '-e', f'server_ip={server_ip}',
            '-e', f'username={username}',
            '-e', f'password={password}',
            '-e', f'data_dir={data_dir}',
            '-e', f'host_role={host_role}',
            '-e', f'remote_host={remote_host}'
        ]

        # 记录命令
        logging.debug(f"Running Ansible command: {' '.join(ansible_command)}")

        # 执行命令并捕获输出
        result = subprocess.run(ansible_command, capture_output=True, text=True)

        # 记录命令输出
        logging.debug(f"Ansible stdout: {result.stdout}")
        logging.debug(f"Ansible stderr: {result.stderr}")


        # 检查命令是否成功
        if result.returncode == 0:
            return True, "部署完成！"
        else:
            return False, f"部署失败：\n{result.stderr}"

    except Exception as e:
        logging.error(f"Ansible 执行异常: {str(e)}")
        return False, f"发生错误：{str(e)}"

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # 获取表单数据
        server_ip = request.form.get('server_ip', '').strip()
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        data_dir = request.form.get('data_dir', '').strip()
        host_role = request.form.get('host_role', '').strip()
        remote_host = request.form.get('remote_host', '').strip()

        # 输入验证
        if not all([server_ip, username, password, data_dir, host_role, remote_host]):
            return "所有字段均为必填项，请填写完整！"

        success, message = run_ansible_playbook(server_ip, username, password, data_dir, host_role, remote_host)
        return message

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
