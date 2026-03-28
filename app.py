from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/exec', methods=['POST'])
def execute():
    cmd = request.form.get('cmd')
    if not cmd:
        return "请输入命令"
    try:
        # 危险：直接拼接命令，未做任何过滤
        result = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, timeout=5)
        return result.decode('utf-8', errors='ignore')
    except subprocess.CalledProcessError as e:
        return f"执行出错：{e.output.decode('utf-8', errors='ignore')}"
    except Exception as e:
        return f"错误：{str(e)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)