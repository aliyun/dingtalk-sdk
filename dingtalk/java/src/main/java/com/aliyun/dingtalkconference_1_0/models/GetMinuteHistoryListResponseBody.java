// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetMinuteHistoryListResponseBody extends TeaModel {
    @NameInMap("list")
    public java.util.List<GetMinuteHistoryListResponseBodyList> list;

    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    public static GetMinuteHistoryListResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetMinuteHistoryListResponseBody self = new GetMinuteHistoryListResponseBody();
        return TeaModel.build(map, self);
    }

    public GetMinuteHistoryListResponseBody setList(java.util.List<GetMinuteHistoryListResponseBodyList> list) {
        this.list = list;
        return this;
    }
    public java.util.List<GetMinuteHistoryListResponseBodyList> getList() {
        return this.list;
    }

    public GetMinuteHistoryListResponseBody setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public GetMinuteHistoryListResponseBody setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public static class GetMinuteHistoryListResponseBodyList extends TeaModel {
        @NameInMap("bizType")
        public Integer bizType;

        @NameInMap("clearReason")
        public String clearReason;

        @NameInMap("duration")
        public Long duration;

        @NameInMap("isCleared")
        public Integer isCleared;

        @NameInMap("isRedirected")
        public Boolean isRedirected;

        @NameInMap("latestBeginTime")
        public Long latestBeginTime;

        @NameInMap("scene")
        public String scene;

        @NameInMap("spaceSize")
        public Long spaceSize;

        @NameInMap("title")
        public String title;

        @NameInMap("unionId")
        public String unionId;

        @NameInMap("userName")
        public String userName;

        @NameInMap("userRole")
        public String userRole;

        @NameInMap("uuid")
        public String uuid;

        public static GetMinuteHistoryListResponseBodyList build(java.util.Map<String, ?> map) throws Exception {
            GetMinuteHistoryListResponseBodyList self = new GetMinuteHistoryListResponseBodyList();
            return TeaModel.build(map, self);
        }

        public GetMinuteHistoryListResponseBodyList setBizType(Integer bizType) {
            this.bizType = bizType;
            return this;
        }
        public Integer getBizType() {
            return this.bizType;
        }

        public GetMinuteHistoryListResponseBodyList setClearReason(String clearReason) {
            this.clearReason = clearReason;
            return this;
        }
        public String getClearReason() {
            return this.clearReason;
        }

        public GetMinuteHistoryListResponseBodyList setDuration(Long duration) {
            this.duration = duration;
            return this;
        }
        public Long getDuration() {
            return this.duration;
        }

        public GetMinuteHistoryListResponseBodyList setIsCleared(Integer isCleared) {
            this.isCleared = isCleared;
            return this;
        }
        public Integer getIsCleared() {
            return this.isCleared;
        }

        public GetMinuteHistoryListResponseBodyList setIsRedirected(Boolean isRedirected) {
            this.isRedirected = isRedirected;
            return this;
        }
        public Boolean getIsRedirected() {
            return this.isRedirected;
        }

        public GetMinuteHistoryListResponseBodyList setLatestBeginTime(Long latestBeginTime) {
            this.latestBeginTime = latestBeginTime;
            return this;
        }
        public Long getLatestBeginTime() {
            return this.latestBeginTime;
        }

        public GetMinuteHistoryListResponseBodyList setScene(String scene) {
            this.scene = scene;
            return this;
        }
        public String getScene() {
            return this.scene;
        }

        public GetMinuteHistoryListResponseBodyList setSpaceSize(Long spaceSize) {
            this.spaceSize = spaceSize;
            return this;
        }
        public Long getSpaceSize() {
            return this.spaceSize;
        }

        public GetMinuteHistoryListResponseBodyList setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

        public GetMinuteHistoryListResponseBodyList setUnionId(String unionId) {
            this.unionId = unionId;
            return this;
        }
        public String getUnionId() {
            return this.unionId;
        }

        public GetMinuteHistoryListResponseBodyList setUserName(String userName) {
            this.userName = userName;
            return this;
        }
        public String getUserName() {
            return this.userName;
        }

        public GetMinuteHistoryListResponseBodyList setUserRole(String userRole) {
            this.userRole = userRole;
            return this;
        }
        public String getUserRole() {
            return this.userRole;
        }

        public GetMinuteHistoryListResponseBodyList setUuid(String uuid) {
            this.uuid = uuid;
            return this;
        }
        public String getUuid() {
            return this.uuid;
        }

    }

}
