// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class PageKanjianRecordProcessRequest extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>o1</p>
     */
    @NameInMap("cursor")
    public String cursor;

    @NameInMap("pageSize")
    public Long pageSize;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>record0001</p>
     */
    @NameInMap("recordId")
    public String recordId;

    public static PageKanjianRecordProcessRequest build(java.util.Map<String, ?> map) throws Exception {
        PageKanjianRecordProcessRequest self = new PageKanjianRecordProcessRequest();
        return TeaModel.build(map, self);
    }

    public PageKanjianRecordProcessRequest setCursor(String cursor) {
        this.cursor = cursor;
        return this;
    }
    public String getCursor() {
        return this.cursor;
    }

    public PageKanjianRecordProcessRequest setPageSize(Long pageSize) {
        this.pageSize = pageSize;
        return this;
    }
    public Long getPageSize() {
        return this.pageSize;
    }

    public PageKanjianRecordProcessRequest setRecordId(String recordId) {
        this.recordId = recordId;
        return this;
    }
    public String getRecordId() {
        return this.recordId;
    }

}
