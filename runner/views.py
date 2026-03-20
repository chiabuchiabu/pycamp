import json
import subprocess
import tempfile
from django.shortcuts import render,get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Lesson
import sys
import os
import uuid

USE_DOCKER = os.getenv("USE_DOCKER", "false") == "true"


def run_python(code):

    try:

        # Docker 安全模式
        if USE_DOCKER:

            container_name = "python-sandbox"
            filename = f"/shared/{uuid.uuid4().hex}.py"

            # 寫入共享 volume
            with open(filename, "w") as f:
                f.write(code)

            cmd = [
                "docker", "exec",
                container_name,
                "python", filename
            ]

        # 本機除錯模式
        else:
            with tempfile.NamedTemporaryFile(
                suffix=".py",
                mode="w",
                delete=False
            ) as f:
                f.write(code)
                filename = f.name

            cmd = [
                sys.executable,
                "-I",
                "-S",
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
        if USE_DOCKER:
            # 刪除共享 volume 檔案
            try:
                if os.path.exists(filename):
                    os.unlink(filename)
            except:
                pass
        else:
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
    lessons = Lesson.objects.all().order_by("id")[:5]
    lesson_6_10 = Lesson.objects.all().order_by("id")[5:10]
    lesson_11_15 = Lesson.objects.all().order_by("id")[10:15]
    lesson_16_20 = Lesson.objects.all().order_by("id")[15:20]
    return render(request, "runner/newhome.html", {
        "lessons": lessons,
        "lesson_6_10": lesson_6_10,
        "lesson_11_15": lesson_11_15,
        "lesson_16_20": lesson_16_20,
    })

def about(request):
    return render(request, "runner/about.html")
def instruction(request):
    return render(request, "runner/instruction.html")

def conten(request,id):
    lesson = get_object_or_404(Lesson, id=id)
    return render(request, "runner/conten.html", {
        "lesson": lesson
    })
