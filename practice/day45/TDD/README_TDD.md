# QA / TDD 실습 (8시간)

## 학습 목표
- 테스트의 종류와 중요성
- TDD 사이클 (Red → Green → Refactor)
- Unit Test / Integration Test 작성
- 프로젝트 적용

## TDD 사이클
1. **Red**: 실패하는 테스트 작성
2. **Green**: 테스트를 통과하는 최소 코드 작성
3. **Refactor**: 코드 정리 (테스트는 계속 통과)

## 예시 (Python + pytest)
```python
# test_incident.py
def test_create_incident():
    incident = Incident(asset_id=1, type="crack", severity="high")
    assert incident.severity == "high"
    assert incident.status == "open"
```

## 실습 과제
1. 도메인 로직(이상 징후 판정)에 대한 Unit Test
2. DB 연동 Integration Test (Docker 활용)
3. 테스트 커버리지 70% 이상 목표
4. 테스트 계획서 작성

자세한 예제는 practice/ 폴더.
