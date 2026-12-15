// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchAddActingManagerRelationsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("items")
    public java.util.List<BatchAddActingManagerRelationsRequestItems> items;

    public static BatchAddActingManagerRelationsRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchAddActingManagerRelationsRequest self = new BatchAddActingManagerRelationsRequest();
        return TeaModel.build(map, self);
    }

    public BatchAddActingManagerRelationsRequest setItems(java.util.List<BatchAddActingManagerRelationsRequestItems> items) {
        this.items = items;
        return this;
    }
    public java.util.List<BatchAddActingManagerRelationsRequestItems> getItems() {
        return this.items;
    }

    public static class BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig extends TeaModel {
        @NameInMap("allowDeptIds")
        public java.util.List<Long> allowDeptIds;

        @NameInMap("allowStaffIds")
        public java.util.List<String> allowStaffIds;

        @NameInMap("selfVisible")
        public Boolean selfVisible;

        public static BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig build(java.util.Map<String, ?> map) throws Exception {
            BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig self = new BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig();
            return TeaModel.build(map, self);
        }

        public BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig setAllowDeptIds(java.util.List<Long> allowDeptIds) {
            this.allowDeptIds = allowDeptIds;
            return this;
        }
        public java.util.List<Long> getAllowDeptIds() {
            return this.allowDeptIds;
        }

        public BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig setAllowStaffIds(java.util.List<String> allowStaffIds) {
            this.allowStaffIds = allowStaffIds;
            return this;
        }
        public java.util.List<String> getAllowStaffIds() {
            return this.allowStaffIds;
        }

        public BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig setSelfVisible(Boolean selfVisible) {
            this.selfVisible = selfVisible;
            return this;
        }
        public Boolean getSelfVisible() {
            return this.selfVisible;
        }

    }

    public static class BatchAddActingManagerRelationsRequestItemsVOrgs extends TeaModel {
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
        public BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig visibleConfig;

        public static BatchAddActingManagerRelationsRequestItemsVOrgs build(java.util.Map<String, ?> map) throws Exception {
            BatchAddActingManagerRelationsRequestItemsVOrgs self = new BatchAddActingManagerRelationsRequestItemsVOrgs();
            return TeaModel.build(map, self);
        }

        public BatchAddActingManagerRelationsRequestItemsVOrgs setFullChain(Boolean fullChain) {
            this.fullChain = fullChain;
            return this;
        }
        public Boolean getFullChain() {
            return this.fullChain;
        }

        public BatchAddActingManagerRelationsRequestItemsVOrgs setFullDeptName(String fullDeptName) {
            this.fullDeptName = fullDeptName;
            return this;
        }
        public String getFullDeptName() {
            return this.fullDeptName;
        }

        public BatchAddActingManagerRelationsRequestItemsVOrgs setManagerStaffIds(java.util.List<String> managerStaffIds) {
            this.managerStaffIds = managerStaffIds;
            return this;
        }
        public java.util.List<String> getManagerStaffIds() {
            return this.managerStaffIds;
        }

        public BatchAddActingManagerRelationsRequestItemsVOrgs setVOrgNo(String vOrgNo) {
            this.vOrgNo = vOrgNo;
            return this;
        }
        public String getVOrgNo() {
            return this.vOrgNo;
        }

        public BatchAddActingManagerRelationsRequestItemsVOrgs setVisibleConfig(BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig visibleConfig) {
            this.visibleConfig = visibleConfig;
            return this;
        }
        public BatchAddActingManagerRelationsRequestItemsVOrgsVisibleConfig getVisibleConfig() {
            return this.visibleConfig;
        }

    }

    public static class BatchAddActingManagerRelationsRequestItems extends TeaModel {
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
        public java.util.List<BatchAddActingManagerRelationsRequestItemsVOrgs> vOrgs;

        public static BatchAddActingManagerRelationsRequestItems build(java.util.Map<String, ?> map) throws Exception {
            BatchAddActingManagerRelationsRequestItems self = new BatchAddActingManagerRelationsRequestItems();
            return TeaModel.build(map, self);
        }

        public BatchAddActingManagerRelationsRequestItems setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchAddActingManagerRelationsRequestItems setToStaffId(String toStaffId) {
            this.toStaffId = toStaffId;
            return this;
        }
        public String getToStaffId() {
            return this.toStaffId;
        }

        public BatchAddActingManagerRelationsRequestItems setVOrgs(java.util.List<BatchAddActingManagerRelationsRequestItemsVOrgs> vOrgs) {
            this.vOrgs = vOrgs;
            return this;
        }
        public java.util.List<BatchAddActingManagerRelationsRequestItemsVOrgs> getVOrgs() {
            return this.vOrgs;
        }

    }

}
