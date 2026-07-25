FROM continuumio/miniconda3

WORKDIR /workspace

COPY ../environment.yml /tmp/environment.yml

RUN conda env create -f /tmp/environment.yml

SHELL ["conda", "run", "-n", "ds", "/bin/bash", "-c"]

EXPOSE 8888

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--no-browser", "--allow-root"]
