.DEFAULT_GOAL := build
.PHONY: build venv test clean

export PATH := $(CURDIR)/venv/bin:$(PATH)
FAMILIES := SaoMaiTapViet SaoMaiTapVietNetDut Xoan XoanNetDut

# Dựng các file font tĩnh TTF từ UFO bằng gftools builder
build:
	gftools builder sources/config.yaml

# Tạo môi trường ảo Python tại venv/ và cài các gói trong requirements.txt
venv:
	python3 -m venv venv
	venv/bin/pip install -r requirements.txt

# Chạy Font Bakery (hồ sơ googlefonts) cho từng họ font, ghi báo cáo vào out/fontbakery/
test:
	mkdir -p out/fontbakery
	@for family in $(FAMILIES); do \
		echo "=== Font Bakery: $$family ==="; \
		fontbakery check-googlefonts \
			--loglevel WARN \
			--succinct \
			--full-lists \
			--ghmarkdown out/fontbakery/$$family.md \
			--html out/fontbakery/$$family.html \
			--json out/fontbakery/$$family.json \
			fonts/ttf/$$family-*.ttf || true; \
	done

# Xóa thư mục báo cáo out/ và môi trường ảo venv/
clean:
	rm -rf out venv
