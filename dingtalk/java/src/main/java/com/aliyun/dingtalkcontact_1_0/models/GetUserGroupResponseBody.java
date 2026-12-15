// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class GetUserGroupResponseBody extends TeaModel {
    @NameInMap("result")
    public GetUserGroupResponseBodyResult result;

    public static GetUserGroupResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetUserGroupResponseBody self = new GetUserGroupResponseBody();
        return TeaModel.build(map, self);
    }

    public GetUserGroupResponseBody setResult(GetUserGroupResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public GetUserGroupResponseBodyResult getResult() {
        return this.result;
    }

    public static class GetUserGroupResponseBodyResult extends TeaModel {
        @NameInMap("clientShow")
        public Boolean clientShow;

        @NameInMap("description")
        public String description;

        @NameInMap("gmtCreate")
        public Long gmtCreate;

        @NameInMap("gmtModified")
        public Long gmtModified;

        @NameInMap("groupCode")
        public String groupCode;

        @NameInMap("groupType")
        public String groupType;

        @NameInMap("name")
        public String name;

        @NameInMap("status")
        public String status;

        public static GetUserGroupResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetUserGroupResponseBodyResult self = new GetUserGroupResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetUserGroupResponseBodyResult setClientShow(Boolean clientShow) {
            this.clientShow = clientShow;
            return this;
        }
        public Boolean getClientShow() {
            return this.clientShow;
        }

        public GetUserGroupResponseBodyResult setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public GetUserGroupResponseBodyResult setGmtCreate(Long gmtCreate) {
            this.gmtCreate = gmtCreate;
            return this;
        }
        public Long getGmtCreate() {
            return this.gmtCreate;
        }

        public GetUserGroupResponseBodyResult setGmtModified(Long gmtModified) {
            this.gmtModified = gmtModified;
            return this;
        }
        public Long getGmtModified() {
            return this.gmtModified;
        }

        public GetUserGroupResponseBodyResult setGroupCode(String groupCode) {
            this.groupCode = groupCode;
            return this;
        }
        public String getGroupCode() {
            return this.groupCode;
        }

        public GetUserGroupResponseBodyResult setGroupType(String groupType) {
            this.groupType = groupType;
            return this;
        }
        public String getGroupType() {
            return this.groupType;
        }

        public GetUserGroupResponseBodyResult setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public GetUserGroupResponseBodyResult setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

    }

}
