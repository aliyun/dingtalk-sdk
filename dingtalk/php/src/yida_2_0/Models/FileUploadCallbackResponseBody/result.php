<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\FileUploadCallbackResponseBody;

use AlibabaCloud\Tea\Model;

class result extends Model
{
    /**
     * @description This parameter is required.
     *
     * @example 1234567890123
     *
     * @var int
     */
    public $fileUploadId;

    /**
     * @description This parameter is required.
     *
     * @example attachments/example.txt
     *
     * @var string
     */
    public $objectName;
    protected $_name = [
        'fileUploadId' => 'fileUploadId',
        'objectName' => 'objectName',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->fileUploadId) {
            $res['fileUploadId'] = $this->fileUploadId;
        }
        if (null !== $this->objectName) {
            $res['objectName'] = $this->objectName;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return result
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['fileUploadId'])) {
            $model->fileUploadId = $map['fileUploadId'];
        }
        if (isset($map['objectName'])) {
            $model->objectName = $map['objectName'];
        }

        return $model;
    }
}
