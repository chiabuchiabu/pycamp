import json
import subprocess
import tempfile
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import sys
import os

USE_DOCKER=os.getenv("USE_DOCKER","false")=="true"

def run_python(code):

    # 建立暫存檔
    with tempfile.NamedTemporaryFile(
        suffix=".py",
        mode="w",
        delete=False
    ) as f:
        f.write(code)
        filename = f.name

    try:

        # Docker 安全模式（正式環境）
        if USE_DOCKER:

            cmd = [
                "docker", "run", "--rm",

                "--network=none",     # 禁止網路
                "--memory=128m",      # 限制記憶體
                "--cpus=0.5",         # 限制 CPU
                "--pids-limit=64",    # 防 fork bomb

                "-v", f"{filename}:/app/code.py:ro",

                "python-sandbox",
                "python", "/app/code.py"
            ]

        # 本機除錯模式（開發用）
        else:

            cmd = [
                sys.executable,
                "-I",   # 隔離模式
                "-S",   # 不載入 site-packages
                filename
            ]


        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=5
        )

        return result.stdout, result.stderr


    except subprocess.TimeoutExpired:
        return "", "⏱️ 執行逾時（超過 5 秒）"

    except Exception as e:
        return "", str(e)

    finally:

        # 刪除暫存檔
        if os.path.exists(filename):
            os.unlink(filename)

@csrf_exempt
def run_api(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"})

    try:
        data = json.loads(request.body)
        code = data.get("code", "")

        out, err = run_python(code)

        return JsonResponse({
            "stdout": out,
            "stderr": err
        })

    except Exception as e:
        return JsonResponse({"stdout": "", "stderr": str(e)})

def home(request):
    return render(request, "runner/home.html")

def lesson1(request):
    return render(request, "runner/lesson1.html")
def lesson2(request):
    return render(request, "runner/lesson2.html")
def lesson3(request):
    return render(request, "runner/lesson3.html")
def lesson4(request):
    return render(request, "runner/lesson4.html")
def lesson5(request):
    return render(request, "runner/lesson5.html")
def lesson6(request):
    return render(request, "runner/lesson6.html")
def lesson7(request):
    return render(request, "runner/lesson7.html")
def lesson8(request):
    return render(request, "runner/lesson8.html")
def lesson9(request):
    return render(request, "runner/lesson9.html")
def lesson10(request):
    return render(request, "runner/lesson10.html")
def lesson11(request):
    return render(request, "runner/lesson11.html")
def lesson12(request):
    return render(request, "runner/lesson12.html")
def about(request):
    return render(request, "runner/about.html")
