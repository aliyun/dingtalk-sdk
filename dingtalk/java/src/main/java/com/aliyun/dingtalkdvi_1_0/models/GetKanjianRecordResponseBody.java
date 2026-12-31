// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianRecordResponseBody extends TeaModel {
    @NameInMap("result")
    public GetKanjianRecordResponseBodyResult result;

    public static GetKanjianRecordResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianRecordResponseBody self = new GetKanjianRecordResponseBody();
        return TeaModel.build(map, self);
    }

    public GetKanjianRecordResponseBody setResult(GetKanjianRecordResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public GetKanjianRecordResponseBodyResult getResult() {
        return this.result;
    }

    public static class GetKanjianRecordResponseBodyResultFields extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>f1</p>
         */
        @NameInMap("id")
        public String id;

        /**
         * <strong>example:</strong>
         * <p>迎宾情况</p>
         */
        @NameInMap("label")
        public String label;

        @NameInMap("listVisible")
        public Boolean listVisible;

        /**
         * <strong>example:</strong>
         * <p>FILLED</p>
         */
        @NameInMap("status")
        public String status;

        /**
         * <strong>example:</strong>
         * <p>single_select</p>
         */
        @NameInMap("type")
        public String type;

        @NameInMap("value")
        public Object value;

        public static GetKanjianRecordResponseBodyResultFields build(java.util.Map<String, ?> map) throws Exception {
            GetKanjianRecordResponseBodyResultFields self = new GetKanjianRecordResponseBodyResultFields();
            return TeaModel.build(map, self);
        }

        public GetKanjianRecordResponseBodyResultFields setId(String id) {
            this.id = id;
            return this;
        }
        public String getId() {
            return this.id;
        }

        public GetKanjianRecordResponseBodyResultFields setLabel(String label) {
            this.label = label;
            return this;
        }
        public String getLabel() {
            return this.label;
        }

        public GetKanjianRecordResponseBodyResultFields setListVisible(Boolean listVisible) {
            this.listVisible = listVisible;
            return this;
        }
        public Boolean getListVisible() {
            return this.listVisible;
        }

        public GetKanjianRecordResponseBodyResultFields setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

        public GetKanjianRecordResponseBodyResultFields setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

        public GetKanjianRecordResponseBodyResultFields setValue(Object value) {
            this.value = value;
            return this;
        }
        public Object getValue() {
            return this.value;
        }

    }

    public static class GetKanjianRecordResponseBodyResult extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>store is clean</p>
         */
        @NameInMap("aiDescription")
        public String aiDescription;

        /**
         * <strong>example:</strong>
         * <p>clip-001</p>
         */
        @NameInMap("bizId")
        public String bizId;

        /**
         * <strong>example:</strong>
         * <p>BV0000000001</p>
         */
        @NameInMap("deviceSn")
        public String deviceSn;

        /**
         * <strong>example:</strong>
         * <p>600000</p>
         */
        @NameInMap("duration")
        public Long duration;

        /**
         * <strong>example:</strong>
         * <p>1760000600000</p>
         */
        @NameInMap("endTime")
        public Long endTime;

        /**
         * <strong>example:</strong>
         * <p>exec0001</p>
         */
        @NameInMap("executionId")
        public String executionId;

        @NameInMap("fields")
        public java.util.List<GetKanjianRecordResponseBodyResultFields> fields;

        /**
         * <strong>example:</strong>
         * <p>task0001</p>
         */
        @NameInMap("mainTaskId")
        public String mainTaskId;

        /**
         * <strong>example:</strong>
         * <p>daily-check</p>
         */
        @NameInMap("mainTaskTitle")
        public String mainTaskTitle;

        /**
         * <strong>example:</strong>
         * <p><a href="https://example.com/media.mp4">https://example.com/media.mp4</a></p>
         */
        @NameInMap("mediaUrl")
        public String mediaUrl;

        /**
         * <strong>example:</strong>
         * <p>URL_EXPIRED</p>
         */
        @NameInMap("reason")
        public String reason;

        /**
         * <strong>example:</strong>
         * <p>record0001</p>
         */
        @NameInMap("recordId")
        public String recordId;

        /**
         * <strong>example:</strong>
         * <p>summarize issues</p>
         */
        @NameInMap("reportContent")
        public String reportContent;

        /**
         * <strong>example:</strong>
         * <p>dingtalk_bv</p>
         */
        @NameInMap("source")
        public String source;

        /**
         * <strong>example:</strong>
         * <p>1760000000000</p>
         */
        @NameInMap("startTime")
        public Long startTime;

        /**
         * <strong>example:</strong>
         * <p>aiSummaried</p>
         */
        @NameInMap("status")
        public String status;

        /**
         * <strong>example:</strong>
         * <p>store check passed</p>
         */
        @NameInMap("summary")
        public String summary;

        /**
         * <strong>example:</strong>
         * <p><a href="https://example.com/thumb.jpg">https://example.com/thumb.jpg</a></p>
         */
        @NameInMap("thumbnailUrl")
        public String thumbnailUrl;

        /**
         * <strong>example:</strong>
         * <p>store-check</p>
         */
        @NameInMap("title")
        public String title;

        /**
         * <strong>example:</strong>
         * <p>100</p>
         */
        @NameInMap("uploadProgress")
        public Long uploadProgress;

        /**
         * <strong>example:</strong>
         * <p>1</p>
         */
        @NameInMap("versionNo")
        public Long versionNo;

        public static GetKanjianRecordResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetKanjianRecordResponseBodyResult self = new GetKanjianRecordResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetKanjianRecordResponseBodyResult setAiDescription(String aiDescription) {
            this.aiDescription = aiDescription;
            return this;
        }
        public String getAiDescription() {
            return this.aiDescription;
        }

        public GetKanjianRecordResponseBodyResult setBizId(String bizId) {
            this.bizId = bizId;
            return this;
        }
        public String getBizId() {
            return this.bizId;
        }

        public GetKanjianRecordResponseBodyResult setDeviceSn(String deviceSn) {
            this.deviceSn = deviceSn;
            return this;
        }
        public String getDeviceSn() {
            return this.deviceSn;
        }

        public GetKanjianRecordResponseBodyResult setDuration(Long duration) {
            this.duration = duration;
            return this;
        }
        public Long getDuration() {
            return this.duration;
        }

        public GetKanjianRecordResponseBodyResult setEndTime(Long endTime) {
            this.endTime = endTime;
            return this;
        }
        public Long getEndTime() {
            return this.endTime;
        }

        public GetKanjianRecordResponseBodyResult setExecutionId(String executionId) {
            this.executionId = executionId;
            return this;
        }
        public String getExecutionId() {
            return this.executionId;
        }

        public GetKanjianRecordResponseBodyResult setFields(java.util.List<GetKanjianRecordResponseBodyResultFields> fields) {
            this.fields = fields;
            return this;
        }
        public java.util.List<GetKanjianRecordResponseBodyResultFields> getFields() {
            return this.fields;
        }

        public GetKanjianRecordResponseBodyResult setMainTaskId(String mainTaskId) {
            this.mainTaskId = mainTaskId;
            return this;
        }
        public String getMainTaskId() {
            return this.mainTaskId;
        }

        public GetKanjianRecordResponseBodyResult setMainTaskTitle(String mainTaskTitle) {
            this.mainTaskTitle = mainTaskTitle;
            return this;
        }
        public String getMainTaskTitle() {
            return this.mainTaskTitle;
        }

        public GetKanjianRecordResponseBodyResult setMediaUrl(String mediaUrl) {
            this.mediaUrl = mediaUrl;
            return this;
        }
        public String getMediaUrl() {
            return this.mediaUrl;
        }

        public GetKanjianRecordResponseBodyResult setReason(String reason) {
            this.reason = reason;
            return this;
        }
        public String getReason() {
            return this.reason;
        }

        public GetKanjianRecordResponseBodyResult setRecordId(String recordId) {
            this.recordId = recordId;
            return this;
        }
        public String getRecordId() {
            return this.recordId;
        }

        public GetKanjianRecordResponseBodyResult setReportContent(String reportContent) {
            this.reportContent = reportContent;
            return this;
        }
        public String getReportContent() {
            return this.reportContent;
        }

        public GetKanjianRecordResponseBodyResult setSource(String source) {
            this.source = source;
            return this;
        }
        public String getSource() {
            return this.source;
        }

        public GetKanjianRecordResponseBodyResult setStartTime(Long startTime) {
            this.startTime = startTime;
            return this;
        }
        public Long getStartTime() {
            return this.startTime;
        }

        public GetKanjianRecordResponseBodyResult setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

        public GetKanjianRecordResponseBodyResult setSummary(String summary) {
            this.summary = summary;
            return this;
        }
        public String getSummary() {
            return this.summary;
        }

        public GetKanjianRecordResponseBodyResult setThumbnailUrl(String thumbnailUrl) {
            this.thumbnailUrl = thumbnailUrl;
            return this;
        }
        public String getThumbnailUrl() {
            return this.thumbnailUrl;
        }

        public GetKanjianRecordResponseBodyResult setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

        public GetKanjianRecordResponseBodyResult setUploadProgress(Long uploadProgress) {
            this.uploadProgress = uploadProgress;
            return this;
        }
        public Long getUploadProgress() {
            return this.uploadProgress;
        }

        public GetKanjianRecordResponseBodyResult setVersionNo(Long versionNo) {
            this.versionNo = versionNo;
            return this;
        }
        public Long getVersionNo() {
            return this.versionNo;
        }

    }

}
