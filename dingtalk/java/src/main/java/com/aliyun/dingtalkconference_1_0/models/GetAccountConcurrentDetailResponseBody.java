// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountConcurrentDetailResponseBody extends TeaModel {
    @NameInMap("list")
    public java.util.List<GetAccountConcurrentDetailResponseBodyList> list;

    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    public static GetAccountConcurrentDetailResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetAccountConcurrentDetailResponseBody self = new GetAccountConcurrentDetailResponseBody();
        return TeaModel.build(map, self);
    }

    public GetAccountConcurrentDetailResponseBody setList(java.util.List<GetAccountConcurrentDetailResponseBodyList> list) {
        this.list = list;
        return this;
    }
    public java.util.List<GetAccountConcurrentDetailResponseBodyList> getList() {
        return this.list;
    }

    public GetAccountConcurrentDetailResponseBody setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public GetAccountConcurrentDetailResponseBody setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public static class GetAccountConcurrentDetailResponseBodyList extends TeaModel {
        @NameInMap("capacity")
        public String capacity;

        @NameInMap("conferenceId")
        public String conferenceId;

        @NameInMap("creator")
        public String creator;

        @NameInMap("creatorName")
        public String creatorName;

        @NameInMap("deptName")
        public String deptName;

        @NameInMap("endTime")
        public String endTime;

        @NameInMap("freeType")
        public String freeType;

        @NameInMap("peakMemberCount")
        public String peakMemberCount;

        @NameInMap("roomCode")
        public String roomCode;

        @NameInMap("startTime")
        public String startTime;

        @NameInMap("timeLength")
        public String timeLength;

        @NameInMap("title")
        public String title;

        @NameInMap("totalMemberCount")
        public String totalMemberCount;

        @NameInMap("userCount")
        public String userCount;

        public static GetAccountConcurrentDetailResponseBodyList build(java.util.Map<String, ?> map) throws Exception {
            GetAccountConcurrentDetailResponseBodyList self = new GetAccountConcurrentDetailResponseBodyList();
            return TeaModel.build(map, self);
        }

        public GetAccountConcurrentDetailResponseBodyList setCapacity(String capacity) {
            this.capacity = capacity;
            return this;
        }
        public String getCapacity() {
            return this.capacity;
        }

        public GetAccountConcurrentDetailResponseBodyList setConferenceId(String conferenceId) {
            this.conferenceId = conferenceId;
            return this;
        }
        public String getConferenceId() {
            return this.conferenceId;
        }

        public GetAccountConcurrentDetailResponseBodyList setCreator(String creator) {
            this.creator = creator;
            return this;
        }
        public String getCreator() {
            return this.creator;
        }

        public GetAccountConcurrentDetailResponseBodyList setCreatorName(String creatorName) {
            this.creatorName = creatorName;
            return this;
        }
        public String getCreatorName() {
            return this.creatorName;
        }

        public GetAccountConcurrentDetailResponseBodyList setDeptName(String deptName) {
            this.deptName = deptName;
            return this;
        }
        public String getDeptName() {
            return this.deptName;
        }

        public GetAccountConcurrentDetailResponseBodyList setEndTime(String endTime) {
            this.endTime = endTime;
            return this;
        }
        public String getEndTime() {
            return this.endTime;
        }

        public GetAccountConcurrentDetailResponseBodyList setFreeType(String freeType) {
            this.freeType = freeType;
            return this;
        }
        public String getFreeType() {
            return this.freeType;
        }

        public GetAccountConcurrentDetailResponseBodyList setPeakMemberCount(String peakMemberCount) {
            this.peakMemberCount = peakMemberCount;
            return this;
        }
        public String getPeakMemberCount() {
            return this.peakMemberCount;
        }

        public GetAccountConcurrentDetailResponseBodyList setRoomCode(String roomCode) {
            this.roomCode = roomCode;
            return this;
        }
        public String getRoomCode() {
            return this.roomCode;
        }

        public GetAccountConcurrentDetailResponseBodyList setStartTime(String startTime) {
            this.startTime = startTime;
            return this;
        }
        public String getStartTime() {
            return this.startTime;
        }

        public GetAccountConcurrentDetailResponseBodyList setTimeLength(String timeLength) {
            this.timeLength = timeLength;
            return this;
        }
        public String getTimeLength() {
            return this.timeLength;
        }

        public GetAccountConcurrentDetailResponseBodyList setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

        public GetAccountConcurrentDetailResponseBodyList setTotalMemberCount(String totalMemberCount) {
            this.totalMemberCount = totalMemberCount;
            return this;
        }
        public String getTotalMemberCount() {
            return this.totalMemberCount;
        }

        public GetAccountConcurrentDetailResponseBodyList setUserCount(String userCount) {
            this.userCount = userCount;
            return this;
        }
        public String getUserCount() {
            return this.userCount;
        }

    }

}
