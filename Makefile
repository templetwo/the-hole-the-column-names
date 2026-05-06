.PHONY: pdf clean

pdf:
	cd build && python3 prepare.py
	cd build && pandoc prepared.md \
		--pdf-engine=xelatex \
		--standalone --toc --toc-depth=1 \
		-V toc-title:"Contents" \
		--number-sections \
		--shift-heading-level-by=-1 \
		--top-level-division=section \
		-o ../the-hole-the-column-names.pdf

clean:
	rm -f build/prepared.md build/*.aux build/*.log build/*.toc
