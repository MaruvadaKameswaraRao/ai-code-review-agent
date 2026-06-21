from app.reviewer import CodeReviewAgent

def test_review_detects_findings():
    diff = '+print("hello")\n+sql = "select * from users"\n+except:\n+    pass'
    result = CodeReviewAgent().review(diff)
    assert len(result.findings) >= 3
    assert any(f.category == "SQL Performance" for f in result.findings)
