// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetActingManagerRelationsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("staffIds")
    public java.util.List<String> staffIds;

    public static BatchGetActingManagerRelationsRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchGetActingManagerRelationsRequest self = new BatchGetActingManagerRelationsRequest();
        return TeaModel.build(map, self);
    }

    public BatchGetActingManagerRelationsRequest setStaffIds(java.util.List<String> staffIds) {
        this.staffIds = staffIds;
        return this;
    }
    public java.util.List<String> getStaffIds() {
        return this.staffIds;
    }

}
