// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class BindKanjianRecordTaskRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>task0001</p>
     */
    @NameInMap("mainTaskId")
    public String mainTaskId;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>manager1234</p>
     */
    @NameInMap("operatorUserId")
    public String operatorUserId;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>record0001</p>
     */
    @NameInMap("recordId")
    public String recordId;

    public static BindKanjianRecordTaskRequest build(java.util.Map<String, ?> map) throws Exception {
        BindKanjianRecordTaskRequest self = new BindKanjianRecordTaskRequest();
        return TeaModel.build(map, self);
    }

    public BindKanjianRecordTaskRequest setMainTaskId(String mainTaskId) {
        this.mainTaskId = mainTaskId;
        return this;
    }
    public String getMainTaskId() {
        return this.mainTaskId;
    }

    public BindKanjianRecordTaskRequest setOperatorUserId(String operatorUserId) {
        this.operatorUserId = operatorUserId;
        return this;
    }
    public String getOperatorUserId() {
        return this.operatorUserId;
    }

    public BindKanjianRecordTaskRequest setRecordId(String recordId) {
        this.recordId = recordId;
        return this;
    }
    public String getRecordId() {
        return this.recordId;
    }

}
