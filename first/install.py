import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))


def main():
    if len(sys.argv) != 1:
        sys.exit("شغّل python first/install.py دون خيارات.")
    if (ROOT / ".env").exists():
        sys.exit("هذه النسخة مجهزة مسبقًا. لم تتغيّر البيانات. شغّل python run.py.")

    from setup import PENDING_ENV, prepare
    prepare()
    from backend.runtime import check_processes, running_services

    with running_services() as (_, processes):
        command = [sys.executable, "-B", "-X", "utf8", str(HERE / "seed.py")]
        try:
            subprocess.run(command, cwd=ROOT, check=True)
        except subprocess.CalledProcessError:
            sys.exit("لم تكتمل بيانات العرض. عالج الخطأ وأعد تشغيل المثبّت.")
        check_processes(processes)
    PENDING_ENV.replace(ROOT / ".env")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("توقف التجهيز. احتفظ بمجلد first حتى يكتمل.")
    except ModuleNotFoundError as error:
        sys.exit(f"المكتبة {error.name} مفقودة. نفّذ python -m pip install -r requirements.txt")
    except (OSError, RuntimeError) as error:
        sys.exit(str(error))
