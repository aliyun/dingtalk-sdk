// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountResourceUsageDetailResponseBody extends TeaModel {
    @NameInMap("list")
    public java.util.List<GetAccountResourceUsageDetailResponseBodyList> list;

    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("totalUsed")
    public Long totalUsed;

    public static GetAccountResourceUsageDetailResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetAccountResourceUsageDetailResponseBody self = new GetAccountResourceUsageDetailResponseBody();
        return TeaModel.build(map, self);
    }

    public GetAccountResourceUsageDetailResponseBody setList(java.util.List<GetAccountResourceUsageDetailResponseBodyList> list) {
        this.list = list;
        return this;
    }
    public java.util.List<GetAccountResourceUsageDetailResponseBodyList> getList() {
        return this.list;
    }

    public GetAccountResourceUsageDetailResponseBody setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public GetAccountResourceUsageDetailResponseBody setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public GetAccountResourceUsageDetailResponseBody setTotalUsed(Long totalUsed) {
        this.totalUsed = totalUsed;
        return this;
    }
    public Long getTotalUsed() {
        return this.totalUsed;
    }

    public static class GetAccountResourceUsageDetailResponseBodyList extends TeaModel {
        @NameInMap("bizType")
        public String bizType;

        @NameInMap("jobNumber")
        public String jobNumber;

        @NameInMap("scene")
        public String scene;

        @NameInMap("sceneCode")
        public String sceneCode;

        @NameInMap("startTime")
        public byte[] startTime;

        @NameInMap("taskUuid")
        public String taskUuid;

        @NameInMap("title")
        public String title;

        @NameInMap("unionId")
        public String unionId;

        @NameInMap("used")
        public Integer used;

        @NameInMap("userDept")
        public String userDept;

        @NameInMap("userName")
        public String userName;

        public static GetAccountResourceUsageDetailResponseBodyList build(java.util.Map<String, ?> map) throws Exception {
            GetAccountResourceUsageDetailResponseBodyList self = new GetAccountResourceUsageDetailResponseBodyList();
            return TeaModel.build(map, self);
        }

        public GetAccountResourceUsageDetailResponseBodyList setBizType(String bizType) {
            this.bizType = bizType;
            return this;
        }
        public String getBizType() {
            return this.bizType;
        }

        public GetAccountResourceUsageDetailResponseBodyList setJobNumber(String jobNumber) {
            this.jobNumber = jobNumber;
            return this;
        }
        public String getJobNumber() {
            return this.jobNumber;
        }

        public GetAccountResourceUsageDetailResponseBodyList setScene(String scene) {
            this.scene = scene;
            return this;
        }
        public String getScene() {
            return this.scene;
        }

        public GetAccountResourceUsageDetailResponseBodyList setSceneCode(String sceneCode) {
            this.sceneCode = sceneCode;
            return this;
        }
        public String getSceneCode() {
            return this.sceneCode;
        }

        public GetAccountResourceUsageDetailResponseBodyList setStartTime(byte[] startTime) {
            this.startTime = startTime;
            return this;
        }
        public byte[] getStartTime() {
            return this.startTime;
        }

        public GetAccountResourceUsageDetailResponseBodyList setTaskUuid(String taskUuid) {
            this.taskUuid = taskUuid;
            return this;
        }
        public String getTaskUuid() {
            return this.taskUuid;
        }

        public GetAccountResourceUsageDetailResponseBodyList setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

        public GetAccountResourceUsageDetailResponseBodyList setUnionId(String unionId) {
            this.unionId = unionId;
            return this;
        }
        public String getUnionId() {
            return this.unionId;
        }

        public GetAccountResourceUsageDetailResponseBodyList setUsed(Integer used) {
            this.used = used;
            return this;
        }
        public Integer getUsed() {
            return this.used;
        }

        public GetAccountResourceUsageDetailResponseBodyList setUserDept(String userDept) {
            this.userDept = userDept;
            return this;
        }
        public String getUserDept() {
            return this.userDept;
        }

        public GetAccountResourceUsageDetailResponseBodyList setUserName(String userName) {
            this.userName = userName;
            return this;
        }
        public String getUserName() {
            return this.userName;
        }

    }

}
