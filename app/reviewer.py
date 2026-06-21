from app.models import Finding, ReviewResponse

class CodeReviewAgent:
    def review(self, diff: str) -> ReviewResponse:
        findings = []
        lower = diff.lower()

        if "print(" in diff:
            findings.append(Finding(
                severity="low",
                category="Observability",
                message="Found direct print statement in changed code.",
                recommendation="Use structured logging instead of print statements for production code."
            ))

        if "except:" in diff or "except exception" in lower:
            findings.append(Finding(
                severity="medium",
                category="Error Handling",
                message="Broad exception handling detected.",
                recommendation="Catch specific exceptions and add meaningful error context."
            ))

        if "select *" in lower:
            findings.append(Finding(
                severity="medium",
                category="SQL Performance",
                message="SELECT * detected in SQL change.",
                recommendation="Select only required columns to reduce IO and improve query performance."
            ))

        if "todo" in lower:
            findings.append(Finding(
                severity="low",
                category="Maintainability",
                message="TODO comment found in changed code.",
                recommendation="Create a tracked issue or resolve the TODO before merging."
            ))

        summary = (
            f"Review completed with {len(findings)} finding(s). "
            "Human review is still required for architecture, security, and business logic decisions."
        )
        return ReviewResponse(summary=summary, findings=findings)
