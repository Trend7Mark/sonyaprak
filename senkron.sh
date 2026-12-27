#!/bin/bash
# SonYaprak çalışma klasörünü GitHub deposuna (sonyaprak) kopyalar.
tar -C /home/user/SonYaprak --exclude='./.git' --exclude='*.zip' --exclude='./demo' --exclude='./denemeler' \
  --exclude='./chatgpt-p3-gelen' --exclude='./gemini-p3-gelen' --exclude='./chatgpt-sonuc' --exclude='./chatgpt-paket-ornek' \
  --exclude='*-yayin.mp4' --exclude='*-temiz.mp4' --exclude='*.bak' --exclude='__pycache__' -cf - . | tar -C /home/user/sonyaprak -xf -
