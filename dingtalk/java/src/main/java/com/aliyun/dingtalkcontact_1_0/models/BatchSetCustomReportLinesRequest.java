// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetCustomReportLinesRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("items")
    public java.util.List<BatchSetCustomReportLinesRequestItems> items;

    public static BatchSetCustomReportLinesRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchSetCustomReportLinesRequest self = new BatchSetCustomReportLinesRequest();
        return TeaModel.build(map, self);
    }

    public BatchSetCustomReportLinesRequest setItems(java.util.List<BatchSetCustomReportLinesRequestItems> items) {
        this.items = items;
        return this;
    }
    public java.util.List<BatchSetCustomReportLinesRequestItems> getItems() {
        return this.items;
    }

    public static class BatchSetCustomReportLinesRequestItems extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("managerStaffId")
        public String managerStaffId;

        @NameInMap("managerStaffIds")
        public java.util.List<String> managerStaffIds;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("staffId")
        public String staffId;

        public static BatchSetCustomReportLinesRequestItems build(java.util.Map<String, ?> map) throws Exception {
            BatchSetCustomReportLinesRequestItems self = new BatchSetCustomReportLinesRequestItems();
            return TeaModel.build(map, self);
        }

        public BatchSetCustomReportLinesRequestItems setManagerStaffId(String managerStaffId) {
            this.managerStaffId = managerStaffId;
            return this;
        }
        public String getManagerStaffId() {
            return this.managerStaffId;
        }

        public BatchSetCustomReportLinesRequestItems setManagerStaffIds(java.util.List<String> managerStaffIds) {
            this.managerStaffIds = managerStaffIds;
            return this;
        }
        public java.util.List<String> getManagerStaffIds() {
            return this.managerStaffIds;
        }

        public BatchSetCustomReportLinesRequestItems setStaffId(String staffId) {
            this.staffId = staffId;
            return this;
        }
        public String getStaffId() {
            return this.staffId;
        }

    }

}
