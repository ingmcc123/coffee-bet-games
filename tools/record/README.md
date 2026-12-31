# 화면 녹화 도구

게임 한 판을 처음부터 결과까지 1080x1920, 30fps MP4로 찍는다. 효과음도 같이 들어간다.

```
python3 tools/record/record.py grandma-is-coming/index.html 33 grandma 80
```

Python의 Playwright, Chrome, ffmpeg가 필요하다. 난수 숫자가 같으면 같은 판이 나온다. 예전 버전을 찍으려면 `git show <커밋>:<파일> > old.html`로 꺼내서 그 파일을 넣는다.
