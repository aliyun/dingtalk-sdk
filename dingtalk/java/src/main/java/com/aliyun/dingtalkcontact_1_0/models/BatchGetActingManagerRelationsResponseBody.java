// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetActingManagerRelationsResponseBody extends TeaModel {
    @NameInMap("data")
    public java.util.List<BatchGetActingManagerRelationsResponseBodyData> data;

    @NameInMap("result")
    public Boolean result;

    public static BatchGetActingManagerRelationsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchGetActingManagerRelationsResponseBody self = new BatchGetActingManagerRelationsResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchGetActingManagerRelationsResponseBody setData(java.util.List<BatchGetActingManagerRelationsResponseBodyData> data) {
        this.data = data;
        return this;
    }
    public java.util.List<BatchGetActingManagerRelationsResponseBodyData> getData() {
        return this.data;
    }

    public BatchGetActingManagerRelationsResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

    public static class BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig extends TeaModel {
        @NameInMap("allowDeptIds")
        public java.util.List<Long> allowDeptIds;

        @NameInMap("allowStaffIds")
        public java.util.List<String> allowStaffIds;

        @NameInMap("selfVisible")
        public Boolean selfVisible;

        public static BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig build(java.util.Map<String, ?> map) throws Exception {
            BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig self = new BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig();
            return TeaModel.build(map, self);
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig setAllowDeptIds(java.util.List<Long> allowDeptIds) {
            this.allowDeptIds = allowDeptIds;
            return this;
        }
        public java.util.List<Long> getAllowDeptIds() {
            return this.allowDeptIds;
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig setAllowStaffIds(java.util.List<String> allowStaffIds) {
            this.allowStaffIds = allowStaffIds;
            return this;
        }
        public java.util.List<String> getAllowStaffIds() {
            return this.allowStaffIds;
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig setSelfVisible(Boolean selfVisible) {
            this.selfVisible = selfVisible;
            return this;
        }
        public Boolean getSelfVisible() {
            return this.selfVisible;
        }

    }

    public static class BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs extends TeaModel {
        @NameInMap("fullChain")
        public Boolean fullChain;

        @NameInMap("fullDeptName")
        public String fullDeptName;

        @NameInMap("managerStaffIds")
        public java.util.List<String> managerStaffIds;

        @NameInMap("vOrgNo")
        public String vOrgNo;

        @NameInMap("visibleConfig")
        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig visibleConfig;

        public static BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs build(java.util.Map<String, ?> map) throws Exception {
            BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs self = new BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs();
            return TeaModel.build(map, self);
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs setFullChain(Boolean fullChain) {
            this.fullChain = fullChain;
            return this;
        }
        public Boolean getFullChain() {
            return this.fullChain;
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs setFullDeptName(String fullDeptName) {
            this.fullDeptName = fullDeptName;
            return this;
        }
        public String getFullDeptName() {
            return this.fullDeptName;
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs setManagerStaffIds(java.util.List<String> managerStaffIds) {
            this.managerStaffIds = managerStaffIds;
            return this;
        }
        public java.util.List<String> getManagerStaffIds() {
            return this.managerStaffIds;
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs setVOrgNo(String vOrgNo) {
            this.vOrgNo = vOrgNo;
            return this;
        }
        public String getVOrgNo() {
            return this.vOrgNo;
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs setVisibleConfig(BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig visibleConfig) {
            this.visibleConfig = visibleConfig;
            return this;
        }
        public BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgsVisibleConfig getVisibleConfig() {
            return this.visibleConfig;
        }

    }

    public static class BatchGetActingManagerRelationsResponseBodyDataRelations extends TeaModel {
        @NameInMap("fromStaffId")
        public String fromStaffId;

        @NameInMap("vOrgs")
        public java.util.List<BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs> vOrgs;

        public static BatchGetActingManagerRelationsResponseBodyDataRelations build(java.util.Map<String, ?> map) throws Exception {
            BatchGetActingManagerRelationsResponseBodyDataRelations self = new BatchGetActingManagerRelationsResponseBodyDataRelations();
            return TeaModel.build(map, self);
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelations setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchGetActingManagerRelationsResponseBodyDataRelations setVOrgs(java.util.List<BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs> vOrgs) {
            this.vOrgs = vOrgs;
            return this;
        }
        public java.util.List<BatchGetActingManagerRelationsResponseBodyDataRelationsVOrgs> getVOrgs() {
            return this.vOrgs;
        }

    }

    public static class BatchGetActingManagerRelationsResponseBodyData extends TeaModel {
        @NameInMap("errorCode")
        public String errorCode;

        @NameInMap("errorMsg")
        public String errorMsg;

        @NameInMap("relations")
        public java.util.List<BatchGetActingManagerRelationsResponseBodyDataRelations> relations;

        @NameInMap("staffId")
        public String staffId;

        @NameInMap("success")
        public Boolean success;

        public static BatchGetActingManagerRelationsResponseBodyData build(java.util.Map<String, ?> map) throws Exception {
            BatchGetActingManagerRelationsResponseBodyData self = new BatchGetActingManagerRelationsResponseBodyData();
            return TeaModel.build(map, self);
        }

        public BatchGetActingManagerRelationsResponseBodyData setErrorCode(String errorCode) {
            this.errorCode = errorCode;
            return this;
        }
        public String getErrorCode() {
            return this.errorCode;
        }

        public BatchGetActingManagerRelationsResponseBodyData setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public BatchGetActingManagerRelationsResponseBodyData setRelations(java.util.List<BatchGetActingManagerRelationsResponseBodyDataRelations> relations) {
            this.relations = relations;
            return this;
        }
        public java.util.List<BatchGetActingManagerRelationsResponseBodyDataRelations> getRelations() {
            return this.relations;
        }

        public BatchGetActingManagerRelationsResponseBodyData setStaffId(String staffId) {
            this.staffId = staffId;
            return this;
        }
        public String getStaffId() {
            return this.staffId;
        }

        public BatchGetActingManagerRelationsResponseBodyData setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

    }

}
