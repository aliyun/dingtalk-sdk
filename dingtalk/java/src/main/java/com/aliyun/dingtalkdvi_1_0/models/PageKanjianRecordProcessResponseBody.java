// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class PageKanjianRecordProcessResponseBody extends TeaModel {
    @NameInMap("result")
    public PageKanjianRecordProcessResponseBodyResult result;

    public static PageKanjianRecordProcessResponseBody build(java.util.Map<String, ?> map) throws Exception {
        PageKanjianRecordProcessResponseBody self = new PageKanjianRecordProcessResponseBody();
        return TeaModel.build(map, self);
    }

    public PageKanjianRecordProcessResponseBody setResult(PageKanjianRecordProcessResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public PageKanjianRecordProcessResponseBodyResult getResult() {
        return this.result;
    }

    public static class PageKanjianRecordProcessResponseBodyResultEventsImages extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>12000</p>
         */
        @NameInMap("timestamp")
        public Long timestamp;

        /**
         * <strong>example:</strong>
         * <p><a href="https://example.com/frame.jpg">https://example.com/frame.jpg</a></p>
         */
        @NameInMap("url")
        public String url;

        public static PageKanjianRecordProcessResponseBodyResultEventsImages build(java.util.Map<String, ?> map) throws Exception {
            PageKanjianRecordProcessResponseBodyResultEventsImages self = new PageKanjianRecordProcessResponseBodyResultEventsImages();
            return TeaModel.build(map, self);
        }

        public PageKanjianRecordProcessResponseBodyResultEventsImages setTimestamp(Long timestamp) {
            this.timestamp = timestamp;
            return this;
        }
        public Long getTimestamp() {
            return this.timestamp;
        }

        public PageKanjianRecordProcessResponseBodyResultEventsImages setUrl(String url) {
            this.url = url;
            return this;
        }
        public String getUrl() {
            return this.url;
        }

    }

    public static class PageKanjianRecordProcessResponseBodyResultEvents extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>normal</p>
         */
        @NameInMap("attentionPriority")
        public String attentionPriority;

        /**
         * <strong>example:</strong>
         * <p>entrance</p>
         */
        @NameInMap("chapterTitle")
        public String chapterTitle;

        /**
         * <strong>example:</strong>
         * <p>shelf is tidy</p>
         */
        @NameInMap("description")
        public String description;

        /**
         * <strong>example:</strong>
         * <p>event0001</p>
         */
        @NameInMap("eventId")
        public String eventId;

        @NameInMap("images")
        public java.util.List<PageKanjianRecordProcessResponseBodyResultEventsImages> images;

        /**
         * <strong>example:</strong>
         * <p>12000</p>
         */
        @NameInMap("keyFrameMs")
        public Long keyFrameMs;

        /**
         * <strong>example:</strong>
         * <p>segment0001</p>
         */
        @NameInMap("parentSegmentId")
        public String parentSegmentId;

        /**
         * <strong>example:</strong>
         * <p>shelf</p>
         */
        @NameInMap("subjectLabel")
        public String subjectLabel;

        /**
         * <strong>example:</strong>
         * <p>15000</p>
         */
        @NameInMap("timestampEndMs")
        public Long timestampEndMs;

        /**
         * <strong>example:</strong>
         * <p>10000</p>
         */
        @NameInMap("timestampStartMs")
        public Long timestampStartMs;

        public static PageKanjianRecordProcessResponseBodyResultEvents build(java.util.Map<String, ?> map) throws Exception {
            PageKanjianRecordProcessResponseBodyResultEvents self = new PageKanjianRecordProcessResponseBodyResultEvents();
            return TeaModel.build(map, self);
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setAttentionPriority(String attentionPriority) {
            this.attentionPriority = attentionPriority;
            return this;
        }
        public String getAttentionPriority() {
            return this.attentionPriority;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setChapterTitle(String chapterTitle) {
            this.chapterTitle = chapterTitle;
            return this;
        }
        public String getChapterTitle() {
            return this.chapterTitle;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setEventId(String eventId) {
            this.eventId = eventId;
            return this;
        }
        public String getEventId() {
            return this.eventId;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setImages(java.util.List<PageKanjianRecordProcessResponseBodyResultEventsImages> images) {
            this.images = images;
            return this;
        }
        public java.util.List<PageKanjianRecordProcessResponseBodyResultEventsImages> getImages() {
            return this.images;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setKeyFrameMs(Long keyFrameMs) {
            this.keyFrameMs = keyFrameMs;
            return this;
        }
        public Long getKeyFrameMs() {
            return this.keyFrameMs;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setParentSegmentId(String parentSegmentId) {
            this.parentSegmentId = parentSegmentId;
            return this;
        }
        public String getParentSegmentId() {
            return this.parentSegmentId;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setSubjectLabel(String subjectLabel) {
            this.subjectLabel = subjectLabel;
            return this;
        }
        public String getSubjectLabel() {
            return this.subjectLabel;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setTimestampEndMs(Long timestampEndMs) {
            this.timestampEndMs = timestampEndMs;
            return this;
        }
        public Long getTimestampEndMs() {
            return this.timestampEndMs;
        }

        public PageKanjianRecordProcessResponseBodyResultEvents setTimestampStartMs(Long timestampStartMs) {
            this.timestampStartMs = timestampStartMs;
            return this;
        }
        public Long getTimestampStartMs() {
            return this.timestampStartMs;
        }

    }

    public static class PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>60000</p>
         */
        @NameInMap("endMs")
        public Long endMs;

        /**
         * <strong>example:</strong>
         * <p>0</p>
         */
        @NameInMap("startMs")
        public Long startMs;

        public static PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals build(java.util.Map<String, ?> map) throws Exception {
            PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals self = new PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals();
            return TeaModel.build(map, self);
        }

        public PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals setEndMs(Long endMs) {
            this.endMs = endMs;
            return this;
        }
        public Long getEndMs() {
            return this.endMs;
        }

        public PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals setStartMs(Long startMs) {
            this.startMs = startMs;
            return this;
        }
        public Long getStartMs() {
            return this.startMs;
        }

    }

    public static class PageKanjianRecordProcessResponseBodyResultSegments extends TeaModel {
        @NameInMap("childEventIds")
        public java.util.List<String> childEventIds;

        /**
         * <strong>example:</strong>
         * <p>check the shelf</p>
         */
        @NameInMap("description")
        public String description;

        /**
         * <strong>example:</strong>
         * <p>shelf-area</p>
         */
        @NameInMap("segmentArea")
        public String segmentArea;

        /**
         * <strong>example:</strong>
         * <p>seg0001</p>
         */
        @NameInMap("segmentId")
        public String segmentId;

        @NameInMap("timeIntervals")
        public java.util.List<PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals> timeIntervals;

        public static PageKanjianRecordProcessResponseBodyResultSegments build(java.util.Map<String, ?> map) throws Exception {
            PageKanjianRecordProcessResponseBodyResultSegments self = new PageKanjianRecordProcessResponseBodyResultSegments();
            return TeaModel.build(map, self);
        }

        public PageKanjianRecordProcessResponseBodyResultSegments setChildEventIds(java.util.List<String> childEventIds) {
            this.childEventIds = childEventIds;
            return this;
        }
        public java.util.List<String> getChildEventIds() {
            return this.childEventIds;
        }

        public PageKanjianRecordProcessResponseBodyResultSegments setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public PageKanjianRecordProcessResponseBodyResultSegments setSegmentArea(String segmentArea) {
            this.segmentArea = segmentArea;
            return this;
        }
        public String getSegmentArea() {
            return this.segmentArea;
        }

        public PageKanjianRecordProcessResponseBodyResultSegments setSegmentId(String segmentId) {
            this.segmentId = segmentId;
            return this;
        }
        public String getSegmentId() {
            return this.segmentId;
        }

        public PageKanjianRecordProcessResponseBodyResultSegments setTimeIntervals(java.util.List<PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals> timeIntervals) {
            this.timeIntervals = timeIntervals;
            return this;
        }
        public java.util.List<PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals> getTimeIntervals() {
            return this.timeIntervals;
        }

    }

    public static class PageKanjianRecordProcessResponseBodyResult extends TeaModel {
        @NameInMap("events")
        public java.util.List<PageKanjianRecordProcessResponseBodyResultEvents> events;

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
         * <p>o1</p>
         */
        @NameInMap("nextCursor")
        public String nextCursor;

        /**
         * <strong>example:</strong>
         * <p>record0001</p>
         */
        @NameInMap("recordId")
        public String recordId;

        @NameInMap("segments")
        public java.util.List<PageKanjianRecordProcessResponseBodyResultSegments> segments;

        public static PageKanjianRecordProcessResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            PageKanjianRecordProcessResponseBodyResult self = new PageKanjianRecordProcessResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public PageKanjianRecordProcessResponseBodyResult setEvents(java.util.List<PageKanjianRecordProcessResponseBodyResultEvents> events) {
            this.events = events;
            return this;
        }
        public java.util.List<PageKanjianRecordProcessResponseBodyResultEvents> getEvents() {
            return this.events;
        }

        public PageKanjianRecordProcessResponseBodyResult setExecutionId(String executionId) {
            this.executionId = executionId;
            return this;
        }
        public String getExecutionId() {
            return this.executionId;
        }

        public PageKanjianRecordProcessResponseBodyResult setHasMore(Boolean hasMore) {
            this.hasMore = hasMore;
            return this;
        }
        public Boolean getHasMore() {
            return this.hasMore;
        }

        public PageKanjianRecordProcessResponseBodyResult setNextCursor(String nextCursor) {
            this.nextCursor = nextCursor;
            return this;
        }
        public String getNextCursor() {
            return this.nextCursor;
        }

        public PageKanjianRecordProcessResponseBodyResult setRecordId(String recordId) {
            this.recordId = recordId;
            return this;
        }
        public String getRecordId() {
            return this.recordId;
        }

        public PageKanjianRecordProcessResponseBodyResult setSegments(java.util.List<PageKanjianRecordProcessResponseBodyResultSegments> segments) {
            this.segments = segments;
            return this;
        }
        public java.util.List<PageKanjianRecordProcessResponseBodyResultSegments> getSegments() {
            return this.segments;
        }

    }

}
