// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetVOrgVisibleConfigsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("items")
    public java.util.List<BatchSetVOrgVisibleConfigsRequestItems> items;

    public static BatchSetVOrgVisibleConfigsRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchSetVOrgVisibleConfigsRequest self = new BatchSetVOrgVisibleConfigsRequest();
        return TeaModel.build(map, self);
    }

    public BatchSetVOrgVisibleConfigsRequest setItems(java.util.List<BatchSetVOrgVisibleConfigsRequestItems> items) {
        this.items = items;
        return this;
    }
    public java.util.List<BatchSetVOrgVisibleConfigsRequestItems> getItems() {
        return this.items;
    }

    public static class BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig extends TeaModel {
        @NameInMap("allowDeptIds")
        public java.util.List<Long> allowDeptIds;

        @NameInMap("allowStaffIds")
        public java.util.List<String> allowStaffIds;

        @NameInMap("selfVisible")
        public Boolean selfVisible;

        public static BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig build(java.util.Map<String, ?> map) throws Exception {
            BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig self = new BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig();
            return TeaModel.build(map, self);
        }

        public BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig setAllowDeptIds(java.util.List<Long> allowDeptIds) {
            this.allowDeptIds = allowDeptIds;
            return this;
        }
        public java.util.List<Long> getAllowDeptIds() {
            return this.allowDeptIds;
        }

        public BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig setAllowStaffIds(java.util.List<String> allowStaffIds) {
            this.allowStaffIds = allowStaffIds;
            return this;
        }
        public java.util.List<String> getAllowStaffIds() {
            return this.allowStaffIds;
        }

        public BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig setSelfVisible(Boolean selfVisible) {
            this.selfVisible = selfVisible;
            return this;
        }
        public Boolean getSelfVisible() {
            return this.selfVisible;
        }

    }

    public static class BatchSetVOrgVisibleConfigsRequestItems extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("fromStaffId")
        public String fromStaffId;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("staffId")
        public String staffId;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("vOrgNo")
        public String vOrgNo;

        @NameInMap("visibleConfig")
        public BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig visibleConfig;

        public static BatchSetVOrgVisibleConfigsRequestItems build(java.util.Map<String, ?> map) throws Exception {
            BatchSetVOrgVisibleConfigsRequestItems self = new BatchSetVOrgVisibleConfigsRequestItems();
            return TeaModel.build(map, self);
        }

        public BatchSetVOrgVisibleConfigsRequestItems setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchSetVOrgVisibleConfigsRequestItems setStaffId(String staffId) {
            this.staffId = staffId;
            return this;
        }
        public String getStaffId() {
            return this.staffId;
        }

        public BatchSetVOrgVisibleConfigsRequestItems setVOrgNo(String vOrgNo) {
            this.vOrgNo = vOrgNo;
            return this;
        }
        public String getVOrgNo() {
            return this.vOrgNo;
        }

        public BatchSetVOrgVisibleConfigsRequestItems setVisibleConfig(BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig visibleConfig) {
            this.visibleConfig = visibleConfig;
            return this;
        }
        public BatchSetVOrgVisibleConfigsRequestItemsVisibleConfig getVisibleConfig() {
            return this.visibleConfig;
        }

    }

}
