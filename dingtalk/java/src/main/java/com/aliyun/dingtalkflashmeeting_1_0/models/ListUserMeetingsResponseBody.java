// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkflashmeeting_1_0.models;

import com.aliyun.tea.*;

public class ListUserMeetingsResponseBody extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("result")
    public ListUserMeetingsResponseBodyResult result;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("success")
    public Boolean success;

    public static ListUserMeetingsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListUserMeetingsResponseBody self = new ListUserMeetingsResponseBody();
        return TeaModel.build(map, self);
    }

    public ListUserMeetingsResponseBody setResult(ListUserMeetingsResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public ListUserMeetingsResponseBodyResult getResult() {
        return this.result;
    }

    public ListUserMeetingsResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class ListUserMeetingsResponseBodyResultItems extends TeaModel {
        @NameInMap("createTime")
        public Long createTime;

        @NameInMap("creator")
        public String creator;

        @NameInMap("endTime")
        public Long endTime;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("flashmeetingKey")
        public String flashmeetingKey;

        @NameInMap("hasSummary")
        public String hasSummary;

        @NameInMap("startTime")
        public Long startTime;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("title")
        public String title;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("url")
        public String url;

        public static ListUserMeetingsResponseBodyResultItems build(java.util.Map<String, ?> map) throws Exception {
            ListUserMeetingsResponseBodyResultItems self = new ListUserMeetingsResponseBodyResultItems();
            return TeaModel.build(map, self);
        }

        public ListUserMeetingsResponseBodyResultItems setCreateTime(Long createTime) {
            this.createTime = createTime;
            return this;
        }
        public Long getCreateTime() {
            return this.createTime;
        }

        public ListUserMeetingsResponseBodyResultItems setCreator(String creator) {
            this.creator = creator;
            return this;
        }
        public String getCreator() {
            return this.creator;
        }

        public ListUserMeetingsResponseBodyResultItems setEndTime(Long endTime) {
            this.endTime = endTime;
            return this;
        }
        public Long getEndTime() {
            return this.endTime;
        }

        public ListUserMeetingsResponseBodyResultItems setFlashmeetingKey(String flashmeetingKey) {
            this.flashmeetingKey = flashmeetingKey;
            return this;
        }
        public String getFlashmeetingKey() {
            return this.flashmeetingKey;
        }

        public ListUserMeetingsResponseBodyResultItems setHasSummary(String hasSummary) {
            this.hasSummary = hasSummary;
            return this;
        }
        public String getHasSummary() {
            return this.hasSummary;
        }

        public ListUserMeetingsResponseBodyResultItems setStartTime(Long startTime) {
            this.startTime = startTime;
            return this;
        }
        public Long getStartTime() {
            return this.startTime;
        }

        public ListUserMeetingsResponseBodyResultItems setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

        public ListUserMeetingsResponseBodyResultItems setUrl(String url) {
            this.url = url;
            return this;
        }
        public String getUrl() {
            return this.url;
        }

    }

    public static class ListUserMeetingsResponseBodyResult extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("hasMore")
        public Boolean hasMore;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("items")
        public java.util.List<ListUserMeetingsResponseBodyResultItems> items;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("nextToken")
        public String nextToken;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("total")
        public Long total;

        public static ListUserMeetingsResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            ListUserMeetingsResponseBodyResult self = new ListUserMeetingsResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public ListUserMeetingsResponseBodyResult setHasMore(Boolean hasMore) {
            this.hasMore = hasMore;
            return this;
        }
        public Boolean getHasMore() {
            return this.hasMore;
        }

        public ListUserMeetingsResponseBodyResult setItems(java.util.List<ListUserMeetingsResponseBodyResultItems> items) {
            this.items = items;
            return this;
        }
        public java.util.List<ListUserMeetingsResponseBodyResultItems> getItems() {
            return this.items;
        }

        public ListUserMeetingsResponseBodyResult setNextToken(String nextToken) {
            this.nextToken = nextToken;
            return this;
        }
        public String getNextToken() {
            return this.nextToken;
        }

        public ListUserMeetingsResponseBodyResult setTotal(Long total) {
            this.total = total;
            return this;
        }
        public Long getTotal() {
            return this.total;
        }

    }

}
