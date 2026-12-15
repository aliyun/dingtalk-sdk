// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetActingManagerRelationVOrgsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("items")
    public java.util.List<BatchSetActingManagerRelationVOrgsRequestItems> items;

    public static BatchSetActingManagerRelationVOrgsRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchSetActingManagerRelationVOrgsRequest self = new BatchSetActingManagerRelationVOrgsRequest();
        return TeaModel.build(map, self);
    }

    public BatchSetActingManagerRelationVOrgsRequest setItems(java.util.List<BatchSetActingManagerRelationVOrgsRequestItems> items) {
        this.items = items;
        return this;
    }
    public java.util.List<BatchSetActingManagerRelationVOrgsRequestItems> getItems() {
        return this.items;
    }

    public static class BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig extends TeaModel {
        @NameInMap("allowDeptIds")
        public java.util.List<Long> allowDeptIds;

        @NameInMap("allowStaffIds")
        public java.util.List<String> allowStaffIds;

        @NameInMap("selfVisible")
        public Boolean selfVisible;

        public static BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig build(java.util.Map<String, ?> map) throws Exception {
            BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig self = new BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig();
            return TeaModel.build(map, self);
        }

        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig setAllowDeptIds(java.util.List<Long> allowDeptIds) {
            this.allowDeptIds = allowDeptIds;
            return this;
        }
        public java.util.List<Long> getAllowDeptIds() {
            return this.allowDeptIds;
        }

        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig setAllowStaffIds(java.util.List<String> allowStaffIds) {
            this.allowStaffIds = allowStaffIds;
            return this;
        }
        public java.util.List<String> getAllowStaffIds() {
            return this.allowStaffIds;
        }

        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig setSelfVisible(Boolean selfVisible) {
            this.selfVisible = selfVisible;
            return this;
        }
        public Boolean getSelfVisible() {
            return this.selfVisible;
        }

    }

    public static class BatchSetActingManagerRelationVOrgsRequestItemsVOrgs extends TeaModel {
        @NameInMap("fullChain")
        public Boolean fullChain;

        @NameInMap("fullDeptName")
        public String fullDeptName;

        @NameInMap("managerStaffIds")
        public java.util.List<String> managerStaffIds;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("vOrgNo")
        public String vOrgNo;

        @NameInMap("visibleConfig")
        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig visibleConfig;

        public static BatchSetActingManagerRelationVOrgsRequestItemsVOrgs build(java.util.Map<String, ?> map) throws Exception {
            BatchSetActingManagerRelationVOrgsRequestItemsVOrgs self = new BatchSetActingManagerRelationVOrgsRequestItemsVOrgs();
            return TeaModel.build(map, self);
        }

        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgs setFullChain(Boolean fullChain) {
            this.fullChain = fullChain;
            return this;
        }
        public Boolean getFullChain() {
            return this.fullChain;
        }

        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgs setFullDeptName(String fullDeptName) {
            this.fullDeptName = fullDeptName;
            return this;
        }
        public String getFullDeptName() {
            return this.fullDeptName;
        }

        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgs setManagerStaffIds(java.util.List<String> managerStaffIds) {
            this.managerStaffIds = managerStaffIds;
            return this;
        }
        public java.util.List<String> getManagerStaffIds() {
            return this.managerStaffIds;
        }

        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgs setVOrgNo(String vOrgNo) {
            this.vOrgNo = vOrgNo;
            return this;
        }
        public String getVOrgNo() {
            return this.vOrgNo;
        }

        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgs setVisibleConfig(BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig visibleConfig) {
            this.visibleConfig = visibleConfig;
            return this;
        }
        public BatchSetActingManagerRelationVOrgsRequestItemsVOrgsVisibleConfig getVisibleConfig() {
            return this.visibleConfig;
        }

    }

    public static class BatchSetActingManagerRelationVOrgsRequestItems extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("fromStaffId")
        public String fromStaffId;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("toStaffId")
        public String toStaffId;

        @NameInMap("vOrgs")
        public java.util.List<BatchSetActingManagerRelationVOrgsRequestItemsVOrgs> vOrgs;

        public static BatchSetActingManagerRelationVOrgsRequestItems build(java.util.Map<String, ?> map) throws Exception {
            BatchSetActingManagerRelationVOrgsRequestItems self = new BatchSetActingManagerRelationVOrgsRequestItems();
            return TeaModel.build(map, self);
        }

        public BatchSetActingManagerRelationVOrgsRequestItems setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchSetActingManagerRelationVOrgsRequestItems setToStaffId(String toStaffId) {
            this.toStaffId = toStaffId;
            return this;
        }
        public String getToStaffId() {
            return this.toStaffId;
        }

        public BatchSetActingManagerRelationVOrgsRequestItems setVOrgs(java.util.List<BatchSetActingManagerRelationVOrgsRequestItemsVOrgs> vOrgs) {
            this.vOrgs = vOrgs;
            return this;
        }
        public java.util.List<BatchSetActingManagerRelationVOrgsRequestItemsVOrgs> getVOrgs() {
            return this.vOrgs;
        }

    }

}
