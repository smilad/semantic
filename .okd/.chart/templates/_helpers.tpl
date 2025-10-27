{{/*
Expand the name of the chart.
*/}}
{{- define "loyalty-auth.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create a default fully qualified app name.
We truncate at 63 chars because some Kubernetes name fields are limited to this (by the DNS naming spec).
If release name contains chart name it will be used as a full name.
*/}}
{{- define "loyalty-auth.fullname" -}}
{{- if .Values.fullnameOverride }}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- $name := default .Chart.Name .Values.nameOverride }}
{{- if contains $name .Release.Name }}
{{- .Release.Name | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}
{{- end }}

{{/*
Create chart name and version as used by the chart label.
*/}}
{{- define "loyalty-auth.chart" -}}
{{- printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Common labels
*/}}
{{- define "loyalty-auth.labels" -}}
helm.sh/chart: {{ include "loyalty-auth.chart" . }}
{{ include "loyalty-auth.selectorLabels" . }}
{{- if .Chart.AppVersion }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
{{- end }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}

{{/*
Selector labels
*/}}
{{- define "loyalty-auth.selectorLabels" -}}
app.kubernetes.io/name: {{ include "loyalty-auth.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end }}

{{- define "loyalty-auth.tplvalues.render" -}}
    {{- if typeIs "string" .value }}
        {{- tpl .value .context }}
    {{- else }}
        {{- tpl (.value | toYaml) .context }}
    {{- end }}
{{- end -}}


{{- define "loyalty-auth.images.image" -}}
{{- $registryName := .Values.image.registry -}}
{{- $repositoryName := .Values.image.repository -}}
{{- $tag := .Values.image.tag | toString -}}

{{- if $registryName }}
{{- printf "%s/%s:%s" $registryName $repositoryName $tag -}}
{{- else -}}
{{- printf "%s:%s" $repositoryName $tag -}}
{{- end -}}
{{- end -}}


{{- define "loyalty-auth.route.host" -}}
  {{- $host := printf "%s-%s" .Values.fullnameOverride .Release.Namespace -}}
  {{- $canonicalName := "" -}}
  {{- if .Values.route.customCanonicalName -}}
    {{- $canonicalName = .Values.route.customCanonicalName -}}
  {{- else -}}
    {{- $cloudTld := "" -}}
    {{- $defaultAccess := "private" -}}
    
    {{- if or (eq "teh-2" .Values.route.region) (eq "teh-1" .Values.route.region) -}}
      {{- $cloudTld = "snappcloud.io" -}}
    {{- else if or (eq "ic" .Values.route.region) (eq "afr" .Values.route.region) -}}
      {{- $cloudTld = "cloud.snapp.ir" -}}
      {{- $defaultAccess = "internal" -}}
    {{- else -}}
      {{- $cloudTld = "snappcloud.io" -}}
    {{- end -}}

    {{- $canonicalName = print "apps." (default $defaultAccess .Values.route.access) "." .Values.route.region "." $cloudTld -}}

    {{- $env := "" -}}
    {{- if eq "okd4" .Values.route.env -}}
      {{- $env = ".okd4" -}}
    {{- end -}}

    {{- $canonicalName = print "apps.ACCESSLEVEL" $env "." .Values.route.region "." $cloudTld -}}
  {{- end -}}

  {{- if .Values.route.host -}}
    {{- print .Values.route.host  }}
  {{- else -}}
    {{- printf "%s.%s" $host $canonicalName -}}
  {{- end -}}
{{- end -}}


{{- define "loyalty-auth.secrets" }}
{{- if .Values.secrets }}
{{- range $k, $v := .Values.secrets }}
{{- if eq (typeOf $v) "string" }}
- name: {{ $.Values.secretnameOverride | replace "-" "_" | upper }}_{{ $k | replace "-" "_"  | upper }}
  valueFrom:
    secretKeyRef:
      key: {{ $.Values.secretnameOverride | replace "-" "_" | upper }}_{{ $k | replace "-" "_"  | upper }}
      name: {{ if $.Values.canary.enabled }}{{ $.Values.fullnameOverride }}-canary-secrets{{ else }}{{ $.Values.fullnameOverride }}-secrets{{ end }}
{{- else }}
- name: {{ $k | replace "-" "_"  | upper }}
  value: {{ toYaml $v | quote -}}
{{- end -}}
{{- end -}}
{{- end -}}
{{- end -}}

{{- define "service.monitor.production.env" -}}
env: production
{{- end }}


{{- define "loyalty-auth.httpproxy.name" -}}
  {{- $host := .Release.Namespace -}}
  {{- $canonicalName := print "apps.ACCESSLEVEL" -}}
  {{- printf "%s.%s" $host $canonicalName -}}
{{- end -}}


{{- define "loyalty-auth.httpproxy.fqdn" -}}
  {{- $host := .Release.Namespace -}}

  {{- $cloudTld := "" -}}
  {{- if or (eq "teh-2" .Values.httpproxy.region) (eq "teh-1" .Values.httpproxy.region) -}}
    {{- $cloudTld = "snappcloud.io" -}}
  {{- else if or (eq "ic" .Values.httpproxy.region) (eq "afr" .Values.httpproxy.region) -}}
    {{- $cloudTld = "cloud.snapp.ir" -}}
  {{- else if (eq "eu-central-1" .Values.httpproxy.region) -}}
    {{- $cloudTld = "cloud.baly.app" -}}
  {{- else -}}
    {{- $cloudTld = "snappcloud.io" -}}
  {{- end -}}

  {{- $canonicalName := print "apps.ACCESSLEVEL." .Values.httpproxy.env "." .Values.httpproxy.region "." $cloudTld -}}

  {{- if .Values.httpproxy.host -}}
    {{- print .Values.httpproxy.host  }}
  {{- else -}}
    {{- printf "%s.%s" $host $canonicalName -}}
  {{- end -}}
{{- end -}}
