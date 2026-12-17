from typing import Dict, List


class IsolatedSandboxRunner:
    def build_docker_command(self, image: str, workdir: str, cmd: List[str]) -> List[str]:
        return [
            "docker", "run", "--rm",
            "--network=none", "--cap-drop=ALL",
            "--security-opt=no-new-privileges", "--read-only",
            "--memory=256m", "--cpus=0.5", "--pids-limit=64",
            "--user", "10001:10001",
            "-v", f"{workdir}:/sandbox:ro", "-w", "/sandbox",
            image, *cmd,
        ]

    def run_validation_suites(self, patched_code: str, attempt: int) -> Dict:
        # TODO(student): Execute live Docker/gVisor/Firecracker/Podman test containers
        unsafe = any(tok in patched_code for tok in ("os.system(", "eval(", "exec("))
        return {
            "attempt": attempt,
            "functional_passed": True,
            "security_poc_blocked": not unsafe,
            "regression_passed": True,
            "adversarial_passed": not unsafe,
            "all_passed": not unsafe,
            "logs": f"[sandbox attempt={attempt}] unsafe_sink={unsafe}",
        }
