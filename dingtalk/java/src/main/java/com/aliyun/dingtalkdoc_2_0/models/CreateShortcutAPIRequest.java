// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdoc_2_0.models;

import com.aliyun.tea.*;

public class CreateShortcutAPIRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("operatorId")
    public String operatorId;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("sourceResourceId")
    public String sourceResourceId;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("sourceResourceType")
    public String sourceResourceType;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("targetResourceId")
    public String targetResourceId;

    @NameInMap("targetResourceName")
    public String targetResourceName;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("targetResourceType")
    public String targetResourceType;

    public static CreateShortcutAPIRequest build(java.util.Map<String, ?> map) throws Exception {
        CreateShortcutAPIRequest self = new CreateShortcutAPIRequest();
        return TeaModel.build(map, self);
    }

    public CreateShortcutAPIRequest setOperatorId(String operatorId) {
        this.operatorId = operatorId;
        return this;
    }
    public String getOperatorId() {
        return this.operatorId;
    }

    public CreateShortcutAPIRequest setSourceResourceId(String sourceResourceId) {
        this.sourceResourceId = sourceResourceId;
        return this;
    }
    public String getSourceResourceId() {
        return this.sourceResourceId;
    }

    public CreateShortcutAPIRequest setSourceResourceType(String sourceResourceType) {
        this.sourceResourceType = sourceResourceType;
        return this;
    }
    public String getSourceResourceType() {
        return this.sourceResourceType;
    }

    public CreateShortcutAPIRequest setTargetResourceId(String targetResourceId) {
        this.targetResourceId = targetResourceId;
        return this;
    }
    public String getTargetResourceId() {
        return this.targetResourceId;
    }

    public CreateShortcutAPIRequest setTargetResourceName(String targetResourceName) {
        this.targetResourceName = targetResourceName;
        return this;
    }
    public String getTargetResourceName() {
        return this.targetResourceName;
    }

    public CreateShortcutAPIRequest setTargetResourceType(String targetResourceType) {
        this.targetResourceType = targetResourceType;
        return this;
    }
    public String getTargetResourceType() {
        return this.targetResourceType;
    }

}
