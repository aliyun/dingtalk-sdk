// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianRecordsResponseBody extends TeaModel {
    @NameInMap("result")
    public ListKanjianRecordsResponseBodyResult result;

    public static ListKanjianRecordsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianRecordsResponseBody self = new ListKanjianRecordsResponseBody();
        return TeaModel.build(map, self);
    }

    public ListKanjianRecordsResponseBody setResult(ListKanjianRecordsResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public ListKanjianRecordsResponseBodyResult getResult() {
        return this.result;
    }

    public static class ListKanjianRecordsResponseBodyResultItems extends TeaModel {
        @NameInMap("bizId")
        public String bizId;

        /**
         * <strong>example:</strong>
         * <p>zhangsan</p>
         */
        @NameInMap("creatorName")
        public String creatorName;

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
         * <p>1760000000000</p>
         */
        @NameInMap("gmtCreate")
        public Long gmtCreate;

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
         * <p>clip-001</p>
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

        public static ListKanjianRecordsResponseBodyResultItems build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianRecordsResponseBodyResultItems self = new ListKanjianRecordsResponseBodyResultItems();
            return TeaModel.build(map, self);
        }

        public ListKanjianRecordsResponseBodyResultItems setBizId(String bizId) {
            this.bizId = bizId;
            return this;
        }
        public String getBizId() {
            return this.bizId;
        }

        public ListKanjianRecordsResponseBodyResultItems setCreatorName(String creatorName) {
            this.creatorName = creatorName;
            return this;
        }
        public String getCreatorName() {
            return this.creatorName;
        }

        public ListKanjianRecordsResponseBodyResultItems setDeviceSn(String deviceSn) {
            this.deviceSn = deviceSn;
            return this;
        }
        public String getDeviceSn() {
            return this.deviceSn;
        }

        public ListKanjianRecordsResponseBodyResultItems setDuration(Long duration) {
            this.duration = duration;
            return this;
        }
        public Long getDuration() {
            return this.duration;
        }

        public ListKanjianRecordsResponseBodyResultItems setEndTime(Long endTime) {
            this.endTime = endTime;
            return this;
        }
        public Long getEndTime() {
            return this.endTime;
        }

        public ListKanjianRecordsResponseBodyResultItems setGmtCreate(Long gmtCreate) {
            this.gmtCreate = gmtCreate;
            return this;
        }
        public Long getGmtCreate() {
            return this.gmtCreate;
        }

        public ListKanjianRecordsResponseBodyResultItems setMainTaskId(String mainTaskId) {
            this.mainTaskId = mainTaskId;
            return this;
        }
        public String getMainTaskId() {
            return this.mainTaskId;
        }

        public ListKanjianRecordsResponseBodyResultItems setMainTaskTitle(String mainTaskTitle) {
            this.mainTaskTitle = mainTaskTitle;
            return this;
        }
        public String getMainTaskTitle() {
            return this.mainTaskTitle;
        }

        public ListKanjianRecordsResponseBodyResultItems setMediaUrl(String mediaUrl) {
            this.mediaUrl = mediaUrl;
            return this;
        }
        public String getMediaUrl() {
            return this.mediaUrl;
        }

        public ListKanjianRecordsResponseBodyResultItems setReason(String reason) {
            this.reason = reason;
            return this;
        }
        public String getReason() {
            return this.reason;
        }

        public ListKanjianRecordsResponseBodyResultItems setRecordId(String recordId) {
            this.recordId = recordId;
            return this;
        }
        public String getRecordId() {
            return this.recordId;
        }

        public ListKanjianRecordsResponseBodyResultItems setSource(String source) {
            this.source = source;
            return this;
        }
        public String getSource() {
            return this.source;
        }

        public ListKanjianRecordsResponseBodyResultItems setStartTime(Long startTime) {
            this.startTime = startTime;
            return this;
        }
        public Long getStartTime() {
            return this.startTime;
        }

        public ListKanjianRecordsResponseBodyResultItems setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

        public ListKanjianRecordsResponseBodyResultItems setThumbnailUrl(String thumbnailUrl) {
            this.thumbnailUrl = thumbnailUrl;
            return this;
        }
        public String getThumbnailUrl() {
            return this.thumbnailUrl;
        }

        public ListKanjianRecordsResponseBodyResultItems setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

        public ListKanjianRecordsResponseBodyResultItems setUploadProgress(Long uploadProgress) {
            this.uploadProgress = uploadProgress;
            return this;
        }
        public Long getUploadProgress() {
            return this.uploadProgress;
        }

    }

    public static class ListKanjianRecordsResponseBodyResult extends TeaModel {
        @NameInMap("hasMore")
        public Boolean hasMore;

        @NameInMap("items")
        public java.util.List<ListKanjianRecordsResponseBodyResultItems> items;

        /**
         * <strong>example:</strong>
         * <p>aWQ6MTAw</p>
         */
        @NameInMap("nextCursor")
        public String nextCursor;

        public static ListKanjianRecordsResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianRecordsResponseBodyResult self = new ListKanjianRecordsResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public ListKanjianRecordsResponseBodyResult setHasMore(Boolean hasMore) {
            this.hasMore = hasMore;
            return this;
        }
        public Boolean getHasMore() {
            return this.hasMore;
        }

        public ListKanjianRecordsResponseBodyResult setItems(java.util.List<ListKanjianRecordsResponseBodyResultItems> items) {
            this.items = items;
            return this;
        }
        public java.util.List<ListKanjianRecordsResponseBodyResultItems> getItems() {
            return this.items;
        }

        public ListKanjianRecordsResponseBodyResult setNextCursor(String nextCursor) {
            this.nextCursor = nextCursor;
            return this;
        }
        public String getNextCursor() {
            return this.nextCursor;
        }

    }

}
