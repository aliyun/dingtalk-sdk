// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchDelActingManagerRelationsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("items")
    public java.util.List<BatchDelActingManagerRelationsRequestItems> items;

    public static BatchDelActingManagerRelationsRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchDelActingManagerRelationsRequest self = new BatchDelActingManagerRelationsRequest();
        return TeaModel.build(map, self);
    }

    public BatchDelActingManagerRelationsRequest setItems(java.util.List<BatchDelActingManagerRelationsRequestItems> items) {
        this.items = items;
        return this;
    }
    public java.util.List<BatchDelActingManagerRelationsRequestItems> getItems() {
        return this.items;
    }

    public static class BatchDelActingManagerRelationsRequestItems extends TeaModel {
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

        public static BatchDelActingManagerRelationsRequestItems build(java.util.Map<String, ?> map) throws Exception {
            BatchDelActingManagerRelationsRequestItems self = new BatchDelActingManagerRelationsRequestItems();
            return TeaModel.build(map, self);
        }

        public BatchDelActingManagerRelationsRequestItems setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchDelActingManagerRelationsRequestItems setToStaffId(String toStaffId) {
            this.toStaffId = toStaffId;
            return this;
        }
        public String getToStaffId() {
            return this.toStaffId;
        }

    }

}
