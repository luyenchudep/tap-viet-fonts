.DEFAULT_GOAL := build
.PHONY: build venv test clean

export PATH := $(CURDIR)/venv/bin:$(PATH)
FAMILIES := SaoMaiTapViet SaoMaiTapVietNetDut Xoan XoanNetDut ThienLy

# Dựng các file font tĩnh TTF từ UFO bằng gftools builder
build:
	gftools builder sources/config.yaml
	python3 scripts/add_stat.py fonts/ttf/*.ttf

# Tạo hai môi trường ảo: venv/ để dựng (gftools), venv-test/ để kiểm (Font Bakery); tách riêng vì hai gói đòi bản glyphsets khác nhau
venv:
	python3 -m venv venv
	venv/bin/pip install -r requirements.txt
	python3 -m venv venv-test
	venv-test/bin/pip install -r requirements-test.txt

# Chạy Font Bakery (hồ sơ googlefonts) cho từng họ font, ghi báo cáo vào out/fontbakery/
test:
	mkdir -p out/fontbakery
	@for family in $(FAMILIES); do \
		echo "=== Font Bakery: $$family ==="; \
		venv-test/bin/fontbakery check-googlefonts \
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
	rm -rf out venv venv-test
