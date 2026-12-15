// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class PageKanjianRecordAnalysisResponseBody extends TeaModel {
    @NameInMap("result")
    public PageKanjianRecordAnalysisResponseBodyResult result;

    public static PageKanjianRecordAnalysisResponseBody build(java.util.Map<String, ?> map) throws Exception {
        PageKanjianRecordAnalysisResponseBody self = new PageKanjianRecordAnalysisResponseBody();
        return TeaModel.build(map, self);
    }

    public PageKanjianRecordAnalysisResponseBody setResult(PageKanjianRecordAnalysisResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public PageKanjianRecordAnalysisResponseBodyResult getResult() {
        return this.result;
    }

    public static class PageKanjianRecordAnalysisResponseBodyResultDetailsItems extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>shelf ok</p>
         */
        @NameInMap("asrText")
        public String asrText;

        /**
         * <strong>example:</strong>
         * <p>shelf is tidy</p>
         */
        @NameInMap("description")
        public String description;

        @NameInMap("keyFrames")
        public java.util.List<String> keyFrames;

        /**
         * <strong>example:</strong>
         * <p>item0001</p>
         */
        @NameInMap("name")
        public String name;

        /**
         * <strong>example:</strong>
         * <p>true</p>
         */
        @NameInMap("result")
        public String result;

        /**
         * <strong>example:</strong>
         * <p>shelf-check</p>
         */
        @NameInMap("taskName")
        public String taskName;

        public static PageKanjianRecordAnalysisResponseBodyResultDetailsItems build(java.util.Map<String, ?> map) throws Exception {
            PageKanjianRecordAnalysisResponseBodyResultDetailsItems self = new PageKanjianRecordAnalysisResponseBodyResultDetailsItems();
            return TeaModel.build(map, self);
        }

        public PageKanjianRecordAnalysisResponseBodyResultDetailsItems setAsrText(String asrText) {
            this.asrText = asrText;
            return this;
        }
        public String getAsrText() {
            return this.asrText;
        }

        public PageKanjianRecordAnalysisResponseBodyResultDetailsItems setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public PageKanjianRecordAnalysisResponseBodyResultDetailsItems setKeyFrames(java.util.List<String> keyFrames) {
            this.keyFrames = keyFrames;
            return this;
        }
        public java.util.List<String> getKeyFrames() {
            return this.keyFrames;
        }

        public PageKanjianRecordAnalysisResponseBodyResultDetailsItems setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public PageKanjianRecordAnalysisResponseBodyResultDetailsItems setResult(String result) {
            this.result = result;
            return this;
        }
        public String getResult() {
            return this.result;
        }

        public PageKanjianRecordAnalysisResponseBodyResultDetailsItems setTaskName(String taskName) {
            this.taskName = taskName;
            return this;
        }
        public String getTaskName() {
            return this.taskName;
        }

    }

    public static class PageKanjianRecordAnalysisResponseBodyResultDetails extends TeaModel {
        @NameInMap("items")
        public java.util.List<PageKanjianRecordAnalysisResponseBodyResultDetailsItems> items;

        /**
         * <strong>example:</strong>
         * <p>12000</p>
         */
        @NameInMap("timestampMs")
        public Long timestampMs;

        public static PageKanjianRecordAnalysisResponseBodyResultDetails build(java.util.Map<String, ?> map) throws Exception {
            PageKanjianRecordAnalysisResponseBodyResultDetails self = new PageKanjianRecordAnalysisResponseBodyResultDetails();
            return TeaModel.build(map, self);
        }

        public PageKanjianRecordAnalysisResponseBodyResultDetails setItems(java.util.List<PageKanjianRecordAnalysisResponseBodyResultDetailsItems> items) {
            this.items = items;
            return this;
        }
        public java.util.List<PageKanjianRecordAnalysisResponseBodyResultDetailsItems> getItems() {
            return this.items;
        }

        public PageKanjianRecordAnalysisResponseBodyResultDetails setTimestampMs(Long timestampMs) {
            this.timestampMs = timestampMs;
            return this;
        }
        public Long getTimestampMs() {
            return this.timestampMs;
        }

    }

    public static class PageKanjianRecordAnalysisResponseBodyResult extends TeaModel {
        @NameInMap("details")
        public java.util.List<PageKanjianRecordAnalysisResponseBodyResultDetails> details;

        /**
         * <strong>example:</strong>
         * <p>exec0001</p>
         */
        @NameInMap("executionId")
        public String executionId;

        @NameInMap("hasMore")
        public Boolean hasMore;

        /**
         * <strong>example:</strong>
         * <p>cGc6bzE</p>
         */
        @NameInMap("nextCursor")
        public String nextCursor;

        /**
         * <strong>example:</strong>
         * <p>record0001</p>
         */
        @NameInMap("recordId")
        public String recordId;

        public static PageKanjianRecordAnalysisResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            PageKanjianRecordAnalysisResponseBodyResult self = new PageKanjianRecordAnalysisResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public PageKanjianRecordAnalysisResponseBodyResult setDetails(java.util.List<PageKanjianRecordAnalysisResponseBodyResultDetails> details) {
            this.details = details;
            return this;
        }
        public java.util.List<PageKanjianRecordAnalysisResponseBodyResultDetails> getDetails() {
            return this.details;
        }

        public PageKanjianRecordAnalysisResponseBodyResult setExecutionId(String executionId) {
            this.executionId = executionId;
            return this;
        }
        public String getExecutionId() {
            return this.executionId;
        }

        public PageKanjianRecordAnalysisResponseBodyResult setHasMore(Boolean hasMore) {
            this.hasMore = hasMore;
            return this;
        }
        public Boolean getHasMore() {
            return this.hasMore;
        }

        public PageKanjianRecordAnalysisResponseBodyResult setNextCursor(String nextCursor) {
            this.nextCursor = nextCursor;
            return this;
        }
        public String getNextCursor() {
            return this.nextCursor;
        }

        public PageKanjianRecordAnalysisResponseBodyResult setRecordId(String recordId) {
            this.recordId = recordId;
            return this;
        }
        public String getRecordId() {
            return this.recordId;
        }

    }

}
