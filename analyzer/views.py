from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from analyzer.models import CodeScanSubmission
from analyzer.services.agent_pipeline import MultiAgentRemediationPipeline
from analyzer.services.ast_sast import run_sast_ast
from analyzer.services.ml_prioritizer import MLVulnerabilityPrioritizer


@api_view(["GET"])
def health(request):
    return Response({"status": "ok", "framework": "Django 6.1.4"})


@api_view(["POST"])
def analyze_code(request):
    project_name = request.data.get("project_name", "untitled")
    language = request.data.get("language", "python")
    filename = request.data.get("filename", "app.py")
    source_code = request.data.get("source_code", "")
    if not source_code:
        return Response({"error": "source_code is required"}, status=status.HTTP_400_BAD_REQUEST)

    findings = run_sast_ast(language, source_code)
    risk_scores = MLVulnerabilityPrioritizer().prioritize(findings)
    patches, validations, final_status = MultiAgentRemediationPipeline().run(source_code, findings)

    report = {
        "project_name": project_name,
        "language": language,
        "findings": findings,
        "risk_scores": risk_scores,
        "patches": patches,
        "validation_results": validations,
        "status": final_status,
    }
    sub = CodeScanSubmission.objects.create(
        project_name=project_name,
        language=language,
        filename=filename,
        source_code=source_code,
        status=final_status,
        report_json=report,
    )
    return Response({"scan_id": str(sub.id), **report}, status=status.HTTP_201_CREATED)
